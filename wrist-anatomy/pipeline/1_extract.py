import bpy,sys,re,numpy as np,pickle
src,out=sys.argv[1:3]
bpy.ops.wm.open_mainfile(filepath=src,use_scripts=False)
rx=re.compile(r"""^(Radius|Ulna|.*(metacarpal|Capitate|Hamate|Lunate|Pisiform|Scaphoid|Trapezium|Trapezoid|Triquetrum) bone|.*phalanx of .*hand|
.*(carpometacarpal|radiocarpal|ulnocarpal|radio-ulnar|intercarpal|carpal|triquetral|scapho|capit|lunat|pis[io]|trapezio|triquetr|metacarpal|metacarpophalangeal|interphalangeal|collateral\ ligament\ of\ wrist).*|
Interosseous\ membrane\ of\ forearm|.*pollicis.*|.*carpi.*|Palmaris.*|Pronator.*|.*pronator.*|Flexor\ digitorum\ (profundus)|.*flexor\ digitorum\ superficialis|Extensor\ digitorum|Extensor\ (indicis|digiti\ minimi)|
Dorsal\ fascia\ of\ hand|Palmar\ aponeurosis|.*retinaculum\ of\ wrist|.*of\ hand|Brachioradialis.*|Palmar\ interossei.*|Common\ flexor.*|.*digits\ of\ hand.*|.*digit\ of\ hand|Tendon\ sheath.*|.*interphalang.*|(Dorsal|Palmar|Interosseous)\ metacarpal.*|.*region\ of\ wrist|Palm|Dorsum\ of\ hand|Radial\ foveola|Synovial.*|.*annular.*|Tendinous.*|.*forearm.*|.*nerve.*)(\.r|\.[oe]\d*r)?$""".replace('\n',''),re.I)
rx=re.compile(rx.pattern.replace('\\ ',' '),re.I)
bad=re.compile(r'\.l$|foot|toe|tarsal|hallu|plantar|leg\b|tibia|fibula|\.[oe]\d*l$|\.[gijts]$|metatars',re.I)
dg=bpy.context.evaluated_depsgraph_get()
res={}
for o in bpy.data.objects:
    if o.type not in('MESH','CURVE') or not rx.match(o.name) or bad.search(o.name): continue
    if 'nerve' in o.name.lower() and not re.search('median|ulnar|radial',o.name,re.I): continue
    o.hide_viewport=False
    for m in o.modifiers: m.show_viewport=True
    dg.update() if hasattr(dg,'update') else None
    e=o.evaluated_get(dg)
    try: me=e.to_mesh()
    except Exception as x: print('fail',o.name,x); continue
    if me is None or not len(me.vertices): print('empty',o.name); continue
    M=np.array(o.matrix_world)
    v=np.empty(len(me.vertices)*3);me.vertices.foreach_get('co',v);v=v.reshape(-1,3)@M[:3,:3].T+M[:3,3]
    me.calc_loop_triangles();t=np.empty(len(me.loop_triangles)*3,int);me.loop_triangles.foreach_get('vertices',t)
    mi=np.array([x.material_index for x in me.loop_triangles])
    raw=None
    if o.type=='MESH':
        d=o.data;rv=np.empty(len(d.vertices)*3);d.vertices.foreach_get('co',rv);raw=(rv.reshape(-1,3)@M[:3,:3].T+M[:3,3],[tuple(p.vertices) for p in d.polygons],[p.material_index for p in d.polygons])
    res[o.name]=dict(v=v,t=t.reshape(-1,3),mi=mi,mats=[s.material.name if s.material else None for s in o.material_slots],col=[c.name for c in o.users_collection],raw=raw,mods=[(m.type,getattr(m,'levels',None),getattr(m,'thickness',None)) for m in o.modifiers],vg=[g.name for g in o.vertex_groups] if o.type=='MESH' else [])
    e.to_mesh_clear()
pickle.dump(res,open(out,'wb'))
for n,r in sorted(res.items()): print(f"{n} | {len(r['v'])}v {len(r['t'])}t | {dict(zip(*np.unique(r['mi'],return_counts=True)))} {r['mats']} | {np.round(r['v'].min(0),3)} {np.round(r['v'].max(0),3)} | {r['mods']}")
