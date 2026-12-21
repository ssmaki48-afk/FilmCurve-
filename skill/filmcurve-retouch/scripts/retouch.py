"""Local FilmCurve skill adapter. The host supplies the authorized photo root."""
import argparse
import hashlib
import json
from pathlib import Path
import sys
from threading import Event
from uuid import uuid4

import numpy as np
import filmcurve_gui as gui
import raw_input
import studio
import finishing
from filmcurve_workflow import EXT


def catalog():
    presets=gui.core.list_digitized_presets()
    registered={p['name']:p['path'] for p in presets}
    trials=gui.local_trials()
    yield dict(id='neutral',model='中性 · 无胶片',kind='neutral',iso=100),gui.core.NEUTRAL,None
    for item in gui.build_catalog(presets):
        key=item['id']
        if key in registered:
            path,digest,kind=registered[key],None,'preset'
        elif key in trials:
            path,digest,_=trials[key]
            kind='trial'
        else:
            continue
        yield dict(id=key,model=item['model'],version=item['version'],iso=item['iso'],kind=kind),str(path),digest


def recipe(spec,films):
    if not isinstance(spec,dict) or set(spec)-{'film','ev','grain','adjust'}:
        raise ValueError('Invalid recipe fields')
    name=spec.get('film','neutral')
    if not isinstance(name,str) or name not in films:
        raise ValueError('Unknown film ID. Use list_films.')
    info,profile,digest=films[name]
    if digest and hashlib.sha256(Path(profile).read_bytes()).hexdigest()!=digest:
        raise ValueError('Film profile checksum mismatch')
    changes=spec.get('adjust',{})
    if not isinstance(changes,dict) or changes.keys() & {'kelvin','coupling'}:
        raise ValueError('Use listed adjustment keys only')
    state=studio.validate_state(dict(kind=info['kind'],key=None if name=='neutral' else name,
        ev=spec.get('ev',0),grain=spec.get('grain',0),soft=True,adjust=finishing.DEFAULTS|changes))
    iso=str(info['iso'])
    params=(state['ev'],profile,state['grain'],dict(state['adjust'],film_iso=int(iso) if iso.isdecimal() and int(iso)>0 else 100))
    return {'format':'FilmCurve-1','settings':state},params


def resolve_photo(root,name):
    if not isinstance(name,str) or not name or Path(name).anchor or ':' in name or '..' in Path(name).parts:
        raise ValueError('Photo names must be relative to the authorized folder')
    p=(root/name).resolve(strict=True)
    if not p.is_relative_to(root) or p.suffix.lower() not in EXT or not p.is_file():
        raise ValueError('Unsupported photo or outside authorized folder')
    return p


def small_source(p):
    original=None
    notes={}
    if p.suffix.lower() in raw_input.RAW_EXTENSIONS:
        developed=raw_input.develop_raw(p,wb_mode='auto')
        notes={k:developed.record.get(k) for k in ('effective_wb_mode','wb_fallback','camera_tone','reference_skipped','edge_defringe')}
        src16=developed.image
    elif p.suffix.lower() in ('.tiff','.tif'):
        src16=gui.tiff_input.load_tiff16(p,assume_srgb=False)
    else:
        with gui.core.open_photo(p) as im:
            original=gui.original_srgb(im)
        original.info.pop('icc_profile',None)
        size=original.size
        original.thumbnail((1536,1536))
        return (original,None),size,notes
    small=gui.proxy_source(None,src16)
    return small,(src16.width,src16.height),notes


def metrics(image):
    a=np.asarray(image.convert('RGB'))
    if 'A' in image.getbands():
        a=a[np.asarray(image.getchannel('A'))>0]
    if not a.size:
        raise ValueError('No visible pixels')
    a=a.reshape(-1,3).astype('f')
    y=a[:,0]*.2126+a[:,1]*.7152+a[:,2]*.0722
    pct=lambda x:round(float(np.mean(x)*100),2)
    return dict(luma_p05_p50_p95=np.percentile(y,[5,50,95]).round(1).tolist(),
        dark_pct=pct(a.max(1)<=3),bright_pct=pct(a.min(1)>=252),
        any_channel_high_pct=pct(a.max(1)>=252),mean_hsv_s_pct=pct(np.ptp(a,axis=1)/np.maximum(a.max(1),1)))


def dispatch(request,root=None):
    if not isinstance(request,dict) or request.get('version')!=1:
        raise ValueError('Expected version 1 JSON object')
    op=request.get('tool')
    fields={'list_films':set(),'inspect_photo':{'files'},'save_preset':{'recipe'},
            'preview':{'files','recipe'},'export':{'files','recipe','format'}}
    if op not in fields or request.keys()-{'version','tool'}!=fields[op]:
        raise ValueError('Unknown operation or wrong arguments')
    entries={x[0]['id']:x for x in catalog()}
    if op=='list_films':
        return dict(films=[x[0] for x in entries.values()],
            controls={k:[lo,hi,default] for k,_,lo,hi,default in finishing.CONTROLS if k not in ('kelvin','coupling')})
    if root is None or not root.is_dir():
        raise ValueError('Choose a local photo folder')
    root=root.resolve(strict=True)
    if 'files' in request:
        names=request['files']
        if not isinstance(names,list) or not names or (op!='export' and len(names)!=1):
            raise ValueError('Specify one photo, or an explicit export list')
        paths=[resolve_photo(root,n) for n in names]
        if len(set(paths))!=len(paths):
            raise ValueError('Duplicate input')
    if op=='inspect_photo':
        (src,sixteen),size,notes=small_source(paths[0])
        image=src if src is not None else gui.tiff16_original_image(sixteen)
        return dict(size=size,raw=notes,metrics=metrics(image))
    preset,params=recipe(request['recipe'],entries)
    if op=='export' and request['format'] not in ('png','tiff16'):
        raise ValueError('Choose png or tiff16')
    if op=='preview':
        (src,sixteen),size,notes=small_source(paths[0])
        image=gui.grain_display(src,sixteen,*params)
    out=root/('FilmCurve-'+op+'-'+uuid4().hex[:12])
    out.mkdir()
    with (out/'preset.json').open('x',encoding='utf8') as f:
        json.dump(preset,f,ensure_ascii=False,indent=2)
    result=dict(folder=out.name,preset='preset.json')
    if op=='preview':
        with (out/'preview.png').open('xb') as f:
            image.save(f,format='PNG',icc_profile=gui.SRGB_ICC)
        result.update(preview='preview.png',raw=notes,metrics=metrics(image))
    elif op=='export':
        warnings=[]
        written,errors=studio.process_batch(paths,out,request['format']=='tiff16',params,
            'auto',False,Event(),lambda n:None,notes=warnings)
        result.update(outputs=[p.name for p in written],errors=errors,warnings=warnings)
    return result


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--root',type=Path)
    args=parser.parse_args()
    try:
        data=dispatch(json.loads(sys.stdin.buffer.read().decode('utf-8-sig')),args.root)
        print(json.dumps(data,ensure_ascii=True,allow_nan=False))
        sys.exit(2 if data.get('errors') else 0)
    except Exception as e:
        print(json.dumps(dict(error=str(e)),ensure_ascii=True))
        sys.exit(1)
