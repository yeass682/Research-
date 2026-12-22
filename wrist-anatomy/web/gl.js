// Small WebGL2 renderer: one shared set of bone matrices, one shader for tissue, one for picking.
(function () {
  const SKIN = `#version 300 es
  precision highp float;
  layout(location=0) in vec4 aPos; layout(location=1) in vec4 aNrm; layout(location=2) in vec4 aFib;
  layout(location=3) in uvec4 aSi; layout(location=4) in vec4 aSw;
  uniform mat4 uBones[22]; uniform mat4 uView, uProj; uniform float uGrow, uShell;
  out vec3 vN, vV, vRest, vFib, vRN; out float vAo, vG, vE;
  flat out uint vB;
  void main(){
    vec3 p = aPos.xyz * .001, n = normalize(aNrm.xyz);
    p += n * (aFib.w * uGrow + uShell);
    mat4 m = uBones[aSi.x]*aSw.x + uBones[aSi.y]*aSw.y + uBones[aSi.z]*aSw.z + uBones[aSi.w]*aSw.w;
    vec4 w = uView * (m * vec4(p,1.));
    vN = mat3(uView) * (mat3(m) * n); vV = -w.xyz; vRest = p; vFib = aFib.xyz; vRN = n;
    vAo = aNrm.w; vG = aPos.w * .001; vE = aFib.w; vB = aSi.x;
    gl_Position = uProj * w;
  }`;
  const TISSUE = `#version 300 es
  precision highp float;
  in vec3 vN, vV, vRest, vFib, vRN; in float vAo, vG, vE; flat in uint vB;
  uniform vec3 uCol, uHaze, uMid; uniform vec2 uFog;
  uniform float uKind, uAlpha, uDim, uGlow, uTime, uPick, uXray;
  out vec4 o;
  float h(vec3 p){ p=fract(p*.3183099+.1); p*=17.; return fract(p.x*p.y*p.z*(p.x+p.y+p.z)); }
  float ns(vec3 x){ vec3 i=floor(x),f=fract(x); f=f*f*(3.-2.*f);
    return mix(mix(mix(h(i),h(i+vec3(1,0,0)),f.x),mix(h(i+vec3(0,1,0)),h(i+vec3(1,1,0)),f.x),f.y),
               mix(mix(h(i+vec3(0,0,1)),h(i+vec3(1,0,1)),f.x),mix(h(i+vec3(0,1,1)),h(i+vec3(1,1,1)),f.x),f.y),f.z); }
  void main(){
    vec3 N = normalize(vN), V = normalize(vV); if(!gl_FrontFacing) N = -N;
    float nv = clamp(dot(N,V),0.,1.), rim = pow(1.-nv,3.);
    if(uXray>.5){ o = vec4(uCol,1.)*(.30+.5*rim); return; }
    vec3 c = uCol; float gloss=24., shine=.18; vec3 q = vRest-uMid;
    if(uKind<.5){            // bone: fine grain, bluish cartilage on the joint faces
      float g = ns(q*9.)*.6+ns(q*24.)*.4; c *= .9+.17*g;
      c = mix(c, vec3(.80,.89,.92), smoothstep(.35,.75,vE)*.75); shine = mix(.12,.4,vE); gloss = mix(18.,60.,vE);
    } else if(uKind<5.5) {   // fibres run along the pull
      vec3 f = normalize(vFib+1e-4), a = q - f*dot(q,f)*.93;
      float d = uKind<1.5||uKind>3.5 ? 15. : uKind<2.5 ? 17. : 11.;
      float s = ns(a*d)*.6+ns(a*d*2.3+7.)*.4;
      float deep = uKind<1.5 ? .30 : uKind<2.5 ? .16 : uKind<3.5 ? .46 : .22;
      c *= 1.+deep*(s-.5)*2.;
      if(uKind>2.5&&uKind<3.5){ c = mix(c, c*vec3(1.18,1.5,1.4)+.03, smoothstep(.66,.86,s)*.5); shine=.24; gloss=22.; }
      if(uKind>1.5&&uKind<2.5){ shine=.5; gloss=46.; }
      if(uKind>4.5){ c = uCol; shine=.1; }
    } else if(uKind<6.5) { shine=.45; gloss=50.; }
    else { shine=.2; gloss=30.; }
    vec3 L1 = normalize(vec3(-.45,.62,.72)), L2 = normalize(vec3(.8,-.1,.45)), L3 = normalize(vec3(.2,.5,-.9));
    float ao = mix(.30,1.,clamp(vAo*1.35,0.,1.));
    float k = clamp(dot(N,L1)*.85+.15,0.,1.), f2 = clamp(dot(N,L2)*.6+.4,0.,1.);
    vec3 lit = vec3(1.06,1.0,.93)*k*.92 + vec3(.55,.70,.74)*f2*.30 + vec3(.26,.32,.34)*(.55+.45*N.y);
    lit *= mix(vec3(.75,.62,.60),vec3(1.),ao)*ao;
    float sp = pow(max(dot(N,normalize(L1+V)),0.),gloss)*shine*ao;
    vec3 r = pow(c,vec3(2.2))*lit + sp*vec3(1.,.97,.92) + rim*max(dot(N,L3),0.)*vec3(.35,.45,.45)*.5*ao;
    if(uGlow>0.){
      float w = fract(vG*.16 + uTime*.55), band = smoothstep(.0,.12,w)*(1.-smoothstep(.12,.42,w));
      r = uKind<2.5 ? mix(r, r*vec3(1.12,.72,.22), band*uGlow*.85) : r*(1.+.22*uGlow) + uGlow*band*.2*vec3(1.,.55,.25);
    }
    if(uPick>0.) r = r*1.16 + rim*uPick*vec3(1.,.83,.48)*.9 + uPick*.025;
    r = r*(1.+r*.12)/(1.+r*.28);
    r = pow(r,vec3(1./2.2));
    float fog = smoothstep(uFog.x,uFog.y,vV.z)*.42; r = mix(r,uHaze,max(fog,uDim));
    float al = uAlpha;
    if(uKind>6.5) al = uAlpha*(.22+1.5*pow(1.-nv,2.)); else if(uAlpha<.99) al = uAlpha*(.6+.8*rim);
    al = clamp(al,0.,1.); o = vec4(r*al,al);
  }`;
  const PICK = `#version 300 es
  precision highp float; flat in uint vB; in float vAo; uniform vec2 uId; out vec4 o;
  void main(){ o = vec4(uId.x, uId.y, (float(vB)+1.)/255., 1.); }`;

  class Renderer {
    constructor(canvas) {
      const gl = this.gl = canvas.getContext('webgl2', { antialias: true, alpha: true, premultipliedAlpha: true, powerPreference: 'high-performance' });
      if (!gl) throw new Error('no-webgl');
      this.canvas = canvas; this.bones = new Float32Array(22 * 16);
      this.setup();
    }
    setup() {
      const gl = this.gl;
      const prog = (v, f) => {
        const p = gl.createProgram();
        for (const [t, s] of [[gl.VERTEX_SHADER, v], [gl.FRAGMENT_SHADER, f]]) { const o = gl.createShader(t); gl.shaderSource(o, s); gl.compileShader(o); if (!gl.getShaderParameter(o, gl.COMPILE_STATUS) && !gl.isContextLost()) throw new Error(gl.getShaderInfoLog(o)); gl.attachShader(p, o); }
        gl.linkProgram(p); const u = {}; const n = gl.getProgramParameter(p, gl.ACTIVE_UNIFORMS);
        for (let i = 0; i < n; i++) { const a = gl.getActiveUniform(p, i); u[a.name.replace('[0]', '')] = gl.getUniformLocation(p, a.name); }
        return { p, u };
      };
      this.tissue = prog(SKIN, TISSUE); this.picker = prog(SKIN, PICK);
      gl.enable(gl.DEPTH_TEST);
      this.fbo = null;
      if (this.data) this.load(this.data, this.meshes);
    }
    load(buf, meshes) {
      const gl = this.gl; this.data = buf; this.meshes = meshes;
      const vb = gl.createBuffer(), ib = gl.createBuffer();
      gl.bindVertexArray(null);
      gl.bindBuffer(gl.ARRAY_BUFFER, vb); gl.bufferData(gl.ARRAY_BUFFER, buf, gl.STATIC_DRAW);
      gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, ib); gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, buf, gl.STATIC_DRAW);
      for (const m of meshes) {
        m.vao = gl.createVertexArray(); gl.bindVertexArray(m.vao); gl.bindBuffer(gl.ARRAY_BUFFER, vb); gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, ib);
        gl.vertexAttribPointer(0, 4, gl.SHORT, false, 0, m.pos); gl.vertexAttribPointer(1, 4, gl.BYTE, true, 0, m.nrm);
        gl.vertexAttribPointer(2, 4, gl.BYTE, true, 0, m.fib); gl.vertexAttribIPointer(3, 4, gl.UNSIGNED_BYTE, 0, m.si);
        gl.vertexAttribPointer(4, 4, gl.UNSIGNED_BYTE, true, 0, m.sw);
        for (let i = 0; i < 5; i++) gl.enableVertexAttribArray(i);
      }
      gl.bindVertexArray(null);
    }
    resize(w, h, dpr) {
      const W = Math.round(w * dpr), H = Math.round(h * dpr);
      if (this.canvas.width !== W || this.canvas.height !== H) { this.canvas.width = W; this.canvas.height = H; }
    }
    use(p, view, proj) { const gl = this.gl; gl.useProgram(p.p); gl.uniformMatrix4fv(p.u.uBones, false, this.bones); gl.uniformMatrix4fv(p.u.uView, false, view); gl.uniformMatrix4fv(p.u.uProj, false, proj); }
    draw(m) { const gl = this.gl; gl.bindVertexArray(m.vao); gl.drawElements(gl.TRIANGLES, m.t * 3, gl.UNSIGNED_SHORT, m.ix); }
    // list: [{m, col, kind, alpha, dim, glow, pick, grow}]
    frame(list, view, proj, time, fog, haze) {
      const gl = this.gl, u = this.tissue.u;
      gl.bindFramebuffer(gl.FRAMEBUFFER, null); gl.viewport(0, 0, this.canvas.width, this.canvas.height);
      gl.disable(gl.BLEND); gl.depthMask(true); gl.colorMask(true, true, true, true); gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT); gl.depthFunc(gl.LEQUAL);
      this.use(this.tissue, view, proj); gl.uniform1f(u.uTime, time); gl.uniform2fv(u.uFog, fog); gl.uniform3fv(u.uHaze, haze); gl.uniform1f(u.uXray, 0);
      const one = d => {
        gl.uniform3fv(u.uCol, d.col); gl.uniform3fv(u.uMid, d.m.c); gl.uniform1f(u.uKind, d.kind); gl.uniform1f(u.uAlpha, d.alpha); gl.uniform1f(u.uDim, d.dim || 0);
        gl.uniform1f(u.uGlow, d.glow || 0); gl.uniform1f(u.uPick, d.pick || 0); gl.uniform1f(u.uGrow, d.kind === 3 ? d.grow || 0 : 0); gl.uniform1f(u.uShell, d.shell || 0); this.draw(d.m);
      };
      for (const d of list) if (d.alpha >= .99) one(d);
      gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA);
      const px = list.filter(d => d.pick); // a faint trace of the chosen part where something covers it
      if (px.length) { gl.depthMask(false); gl.depthFunc(gl.GREATER); gl.uniform1f(u.uXray, 1); for (const d of px) one(d); gl.uniform1f(u.uXray, 0); gl.depthMask(true); gl.depthFunc(gl.LEQUAL); }
      for (const d of list.filter(d => d.alpha < .99).sort((a, b) => a.kind - b.kind)) { // depth first, so only the nearest see-through layer shows
        gl.colorMask(false, false, false, false); one(d); gl.colorMask(true, true, true, true); one(d);
      }
      gl.bindVertexArray(null);
    }
    // draws ids into a small buffer; returns {w,h,px}
    ids(list, view, proj, w, h, grow) {
      const gl = this.gl; w = Math.max(1, Math.round(w)); h = Math.max(1, Math.round(h));
      if (!this.fbo || this.fw !== w || this.fh !== h) {
        if (this.fbo) { gl.deleteFramebuffer(this.fbo); gl.deleteTexture(this.ft); gl.deleteRenderbuffer(this.fd); }
        this.fbo = gl.createFramebuffer(); this.ft = gl.createTexture(); this.fd = gl.createRenderbuffer(); this.fw = w; this.fh = h;
        gl.bindTexture(gl.TEXTURE_2D, this.ft); gl.texStorage2D(gl.TEXTURE_2D, 1, gl.RGBA8, w, h);
        gl.bindRenderbuffer(gl.RENDERBUFFER, this.fd); gl.renderbufferStorage(gl.RENDERBUFFER, gl.DEPTH_COMPONENT24, w, h);
        gl.bindFramebuffer(gl.FRAMEBUFFER, this.fbo); gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0, gl.TEXTURE_2D, this.ft, 0); gl.framebufferRenderbuffer(gl.FRAMEBUFFER, gl.DEPTH_ATTACHMENT, gl.RENDERBUFFER, this.fd);
      }
      gl.bindFramebuffer(gl.FRAMEBUFFER, this.fbo); gl.viewport(0, 0, w, h); gl.disable(gl.BLEND); gl.depthMask(true); gl.depthFunc(gl.LEQUAL); gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
      this.use(this.picker, view, proj); const u = this.picker.u; gl.uniform1f(u.uGrow, grow || 0); gl.uniform1f(u.uShell, 0);
      for (const d of list) { const i = this.meshes.indexOf(d.m) + 1; gl.uniform2f(u.uId, (i & 255) / 255, (i >> 8) / 255); this.draw(d.m); }
      const px = new Uint8Array(w * h * 4); gl.readPixels(0, 0, w, h, gl.RGBA, gl.UNSIGNED_BYTE, px);
      gl.bindVertexArray(null); gl.bindFramebuffer(gl.FRAMEBUFFER, null); return { w, h, px };
    }
  }
  window.HandGL = Renderer;
})();
