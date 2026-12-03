/* ZION FREQUENCY ENGINE · shaders GLSL ES 3.00 (WebGL2). Partículas 100% procedurais na GPU (sem estado): estável e escalável. */
const ZShaders = (() => {
const COMMON = `#version 300 es
precision highp float; precision highp int;
uniform float uTime, uPhase, uGain, uBass, uSub, uMid, uHigh, uTurb, uBeat, uBreath, uPxScale, uPointMax, uWeight, uK2, uMirror, uMaskSoft, uHue, uSat;
uniform int uUni, uCount, uMode;
uniform vec3 uC0, uC1, uC2, uCam;
uniform vec4 uP;      // x: tamanho, y: fluxo, z: profundidade, w: densidade visual
uniform vec2 uLook;   // yaw, pitch (rad)
uniform vec4 uDome;   // x: cobertura/2 (rad), y: rotação (rad), z: k1, w: radiusScale
uniform vec2 uDomeC; uniform vec2 uWide; uniform float uFov, uAspect;
const float PI = 3.14159265;
uint hsh(uint x){ x ^= x>>16; x*=0x7feb352dU; x^=x>>15; x*=0x846ca68bU; x^=x>>16; return x; }
float rnd(uint id, uint k){ return float(hsh(id*747796405u + k*2891336453u + 1013904223u)) / 4294967295.0; }
vec3 hueRot(vec3 c, float a, float s){ float l = dot(c, vec3(.299,.587,.114)); c = mix(vec3(l), c, s); float ca=cos(a), sa=sin(a);
  mat3 m = mat3(.299+.701*ca+.168*sa, .587-.587*ca+.330*sa, .114-.114*ca-.497*sa,  .299-.299*ca-.328*sa, .587+.413*ca+.035*sa, .114-.114*ca+.292*sa,  .299-.300*ca+1.25*sa, .587-.588*ca-1.05*sa, .114+.886*ca-.203*sa); return max(m*c, 0.0); }
`;
const VERT = COMMON + `
out vec4 vCol; out float vR;
vec3 P; float S; vec3 C; float A;
float wv(vec2 p, float ph, float amp){ // ondas 3D: soma de ondas direcionais (não periódica a olho nu)
  return amp*(0.55*sin(dot(p,vec2(0.21,0.13))+ph*0.9) + 0.30*sin(dot(p,vec2(-0.12,0.27))+ph*1.3+1.7) + 0.22*sin(dot(p,vec2(0.37,-0.31))+ph*1.7+3.1) + 0.12*sin(dot(p,vec2(0.71,0.52))+ph*2.3)); }
vec3 sph(uint id, float r1, float r2){ float z=1.-2.*r1, a=2.*PI*r2, rr=sqrt(max(0.,1.-z*z)); return vec3(rr*cos(a), z, rr*sin(a)); }
vec3 pal(float t){ t = fract(t); return t<.5 ? mix(uC0,uC1,t*2.) : mix(uC1,uC2,(t-.5)*2.); }

void ocean(uint id, float u){
  float r1=rnd(id,1u), r2=rnd(id,2u), r3=rnd(id,3u), r4=rnd(id,4u); float k = float(id%3u);
  float n = 260.; float amp = (0.55 + 0.9*uTurb + 0.6*uBass) * uP.z;
  if (u < .82){ float x=(r1-.5)*46., z=r2*58.-8.; float y0 = k==0.?4.2: k==1.? -.6 : -6.5; float a = k==0.?1.:k==1.?.7:.45;
    float y = y0 + wv(vec2(x,z), uPhase*1.1, amp*a*(1.+.35*k));
    P=vec3(x,y,z); float h=clamp(y-y0,-1.,1.)*.5+.5; C = mix(uC0,uC1,h)*(k==2.?.5: k==1.?.75:1.); C += uC2*pow(h,4.)*.8*(.4+uMid); S=.11*(.7+r3)*uP.x*(1.+.6*uMid); A=.85*(.5+.5*r4); }
  else { P=vec3((r1-.5)*40., (r2-.5)*14.+mod(uPhase*.25*uP.y+r3*14.,14.)-7., r4*40.-4.); C=mix(uC1,uC2,r3); S=.07*uP.x*(.6+r4); A=.5*(.5+.5*sin(uTime*.7+r1*50.)); }
}
void universe(uint id, float u){
  float r1=rnd(id,1u), r2=rnd(id,2u), r3=rnd(id,3u), r4=rnd(id,4u);
  float ph = uPhase;
  if (u < .78){ // estrelas com viagem lenta (fluxo radial)
    vec3 d = sph(id,r1,r2); float R = mod(r3*90. + ph*1.6*uP.y, 90.) + 6.; P = d*R; float f = smoothstep(6.,14.,R)*smoothstep(96.,70.,R);
    C = mix(vec3(.75,.85,1.), vec3(1.,.85,.65), r4*r4); S=.07*uP.x*(0.4+1.4*r4*r4)*(1.+R*.005); A=f*(.35+.65*r4); }
  else { float k = floor(r3*5.); vec3 cen = vec3(sin(k*2.4)*28., cos(k*3.1)*14., 30.+cos(k*1.7)*30.)*uP.z; vec3 off = sph(id,r1,r2)*pow(r4,.55); off *= (0.6+.4*sin(k*5.))*24.; off += 2.5*vec3(sin(ph*.05+r1*9.), cos(ph*.06+r2*8.), sin(ph*.04+r4*7.));
    P = cen+off; C = pal(k*.21 + r1*.15); S=.6*uP.x*(.6+r2); A=.11*(.5+uBass*.4); }
}
void aurora(uint id, float u){
  float r1=rnd(id,1u), r2=rnd(id,2u), r3=rnd(id,3u); float L = float(id%3u); float R = 13.+L*7.; float a = (r1-.5)*6.2832; float y = 9.+r2*26.; float sect = .35+.65*smoothstep(-.2,.8,sin(a*1.5+uPhase*.05+L*2.1));
  float sway = 4.5*sin(a*3.+y*.11+uPhase*.28*uP.y+L*2.) + 2.2*sin(a*7.-uPhase*.19+y*.07)*(.5+uTurb) + 1.5*uMid*sin(y*.2+uPhase);
  vec3 p = vec3((R+sway)*sin(a), y, (R+sway)*cos(a)); P = p;
  float ray = .5+.5*sin(a*55.+uPhase*.35+L*3.)*sin(a*21.-uPhase*.2); float vt = clamp((y-9.)/26.,0.,1.);
  C = mix(mix(uC0,uC1,smoothstep(0.,.5,vt)), uC2, smoothstep(.45,1.,vt)); A = (.35+.8*ray)*sin(PI*clamp(r2,.02,.98))*(1.-.3*L)*(.7+.6*uMid)*sect*2.0; S=.22*uP.x*(.7+r3);
}
void golden(uint id, float u){
  float r1=rnd(id,1u), r2=rnd(id,2u), r3=rnd(id,3u), r4=rnd(id,4u); vec3 p0 = (vec3(r1,r2,r3)-.5)*vec3(46.,28.,46.)+vec3(0.,4.,12.); float ph=uPhase*uP.y, T=2.2+4.*uTurb;
  vec3 d = vec3(sin(p0.y*.31+ph*.4)+sin(p0.z*.22-ph*.31), sin(p0.z*.27+ph*.36)+.6, sin(p0.x*.29+ph*.33)+sin(p0.y*.2+ph*.2))*T + .7*vec3(sin(ph*.7+r4*30.),cos(ph*.6+r3*40.),sin(ph*.5+r2*50.));
  P = p0 + d; C = mix(uC0,uC1,r4*.8+.2*uBass) + uC2*.25*pow(r3,6.); S=.09*uP.x*(.5+r4*1.3)*(1.+.7*uBass); A=.35+.4*r2*sin(uTime*.6+r1*60.)*.5+.3;
}
void forest(uint id, float u){
  float r1=rnd(id,1u), r2=rnd(id,2u), r3=rnd(id,3u), r4=rnd(id,4u); uint m = id%6u;
  if (m==0u){ float a = r1*2.*PI, rr = 12.+r2*30.; float y=-8.+r3*40.; P = vec3(cos(a)*rr+.5*sin(y*.2+uPhase*.2), y, sin(a)*rr); C=uC0*.5*(.4+.6*r4); S=.1*uP.x*(.6+r4); A=.35; }
  else if (m==1u){ float x=(r1-.5)*60., z=r2*60.; float t=r3*30.; P=vec3(x+t*.35, 30.-t - 0.+(r4-.5)*1.5, z+ (r4-.5)*3.); C=uC2*.9; S=.08*uP.x; A=.18*(.6+uMid)*smoothstep(0.,6.,t)*smoothstep(30.,24.,t); }
  else { vec3 p0=(vec3(r1,r2,r3)-.5)*vec3(50.,30.,50.)+vec3(0.,2.,14.); P=p0+vec3(sin(uPhase*.2*uP.y+r4*40.)*2., mod(uPhase*.35*uP.y+r1*30.,12.)-6.+r2, cos(uPhase*.17+r3*50.)*2.); C=mix(uC0,uC1,r4); S=.1*uP.x*(.5+r4)*(1.+.4*uBass); A=.45*(.5+.5*sin(uTime*(.5+r1)+r2*60.)); }
}
void cosmic(uint id, float u){
  float r1=rnd(id,1u), r2=rnd(id,2u), r3=rnd(id,3u), r4=rnd(id,4u); float b = uBreath; float L=float(id%3u);
  vec3 d = sph(id,r1,r2); float R = (9.+L*7.) + (4.5+L*1.5)*b*uP.z; R += .6*sin(uPhase*.4+r3*30.)*uTurb + .5*uBass;
  P = d*R; C = mix(mix(uC0,uC1,d.y*.5+.5),uC2,r3*.35+.25*b); S=.1*uP.x*(.6+r4)*(1.+.5*b); A=.45*(.55+.45*b);
}
void water(uint id, float u){
  float r1=rnd(id,1u), r2=rnd(id,2u), r3=rnd(id,3u), r4=rnd(id,4u);
  if (u<.7){ float x=(r1-.5)*60., z=r2*60.-6.; float y=0.; for(int i=0;i<4;i++){ float fi=float(i); vec2 c=vec2(sin(fi*2.1+uPhase*.03)*18., 14.+cos(fi*1.7)*16.); float d=length(vec2(x,z)-c); y += (.8+uTurb)*sin(d*.9-uPhase*1.2*uP.y-fi)*exp(-d*.05); }
    P=vec3(x,4.+y,z); float h=y*.5+.5; C=mix(uC0,uC1,clamp(h,0.,1.)); S=.1*uP.x*(.6+r3); A=.5*(.5+.5*r4); }
  else { float x=(r1-.5)*50., z=r2*50.; float yy=mod(r3*20.+uPhase*(.6+r4*.8)*uP.y,20.); P=vec3(x,4.-yy,z); C=mix(uC1,uC2,r4); S=.06*uP.x; A=(.25+.35*uMid)*smoothstep(0.,2.,yy)*(1.-yy/20.); }
}
void sacred(uint id, float u){
  float r1=rnd(id,1u), r2=rnd(id,2u), r3=rnd(id,3u); float L=float(id%7u); float n = 6.+floor(mod(uPhase*.02,3.))*2.; float th = r1*2.*PI; float ph=uPhase*.07*uP.y*(1.+L*.15);
  float f = 0.62+.38*cos(n*th+ph) ; float R = (3.5+L*2.6)*f*(1.+.08*uBass); float ang = th + ph*.5*(mod(L,2.)*2.-1.);
  P = vec3(R*cos(ang), 14.+ (L-3.)*.9+ .5*sin(th*3.+uPhase*.1), R*sin(ang)+6.); C = mix(uC0,uC1,L/6.); C=mix(C,uC2,.35*f); S=.09*uP.x*(.6+r2); A=.5*(.4+.6*f);
}
void nebula(uint id, float u){
  float r1=rnd(id,1u), r2=rnd(id,2u), r3=rnd(id,3u), r4=rnd(id,4u); float k=floor(r4*4.); vec3 cen=vec3(sin(k*1.9)*20.,cos(k*2.3)*10.+4.,28.+sin(k*3.7)*18.);
  vec3 q=sph(id,r1,r2)*pow(r3,.55); vec3 off=q*(10.+6.*sin(k*4.)); off += 4.*vec3(sin(q.y*3.+uPhase*.05*uP.y), sin(q.z*3.-uPhase*.04), sin(q.x*3.+uPhase*.03));
  P=cen+off*uP.z; C=pal(k*.27+length(q)*.25); S=1.0*uP.x*(.5+r3); A=.10*(1.-length(q)*.45)*(.7+.5*uBass);
  if (id%5u==0u){ vec3 d=sph(id,r1,r2); P=d*(40.+r3*40.); C=vec3(.9,.95,1.); S=.07*uP.x; A=.6*r3; }
}
void zen(uint id, float u){
  float r1=rnd(id,1u), r2=rnd(id,2u), r3=rnd(id,3u); float K=float(id%5u); float rad = mod(uPhase*.35*uP.y + K*3.+ r3*0., 18.) + 1.; float th=r1*2.*PI;
  float fade=smoothstep(0.,3.,rad)*smoothstep(19.,12.,rad); float wob=.3*sin(th*5.+uPhase*.3)*uTurb; P=vec3((rad+wob)*cos(th), 12.+.6*sin(rad*.5-uPhase*.3), (rad+wob)*sin(th)+4.);
  C=mix(uC0,uC1,K/4.)*(.8+.2*r2); S=.1*uP.x*(.6+r2); A=.45*fade*step(r2,.55);
}
void relax(uint id, float u){
  float r1=rnd(id,1u), r2=rnd(id,2u), r3=rnd(id,3u), r4=rnd(id,4u); float ph=uPhase*.5*uP.y; vec3 p0=(vec3(r1,r2,r3)-.5)*vec3(44.,26.,44.)+vec3(0.,4.,14.);
  P=p0+vec3(sin(ph*.3+r4*40.)*1.6, mod(ph*.4+r2*20.,6.)-3., cos(ph*.25+r1*60.)*1.6); C=mix(uC0,uC1,r4)*(.7+.3*uBreath); S=.1*uP.x*(.6+r4)*(.9+.2*uBreath); A=(.3+.25*uBreath)*step(r3,.7);
}
void signature(uint id, float u){
  if (u<.35){ ocean(id, u/.35*.8); C=mix(C, uC1, .3); }
  else if (u<.65){ golden(id, (u-.35)/.3); }
  else if (u<.8){ forest(id, (u-.65)/.15); C=mix(C, uC0, .4); }
  else { cosmic(id, (u-.8)/.2); }
}
void main(){
  uint id = uint(gl_VertexID); float u = float(id)/float(max(uCount,1)); S=0.; A=0.; C=vec3(0.); P=vec3(0.);
  if (uUni==0) ocean(id,u); else if (uUni==1) universe(id,u); else if (uUni==2) aurora(id,u); else if (uUni==3) golden(id,u); else if (uUni==4) forest(id,u);
  else if (uUni==5) cosmic(id,u); else if (uUni==6) water(id,u); else if (uUni==7) sacred(id,u); else if (uUni==8) nebula(id,u); else if (uUni==9) zen(id,u);
  else if (uUni==10) relax(id,u); else signature(id,u);
  // câmera: órbita lenta (yaw/pitch) em torno da origem
  vec3 v = P - uCam; float cy=cos(uLook.x), sy=sin(uLook.x); v = vec3(cy*v.x - sy*v.z, v.y, sy*v.x + cy*v.z); float cp=cos(uLook.y), sp=sin(uLook.y); v = vec3(v.x, cp*v.y - sp*v.z, sp*v.y + cp*v.z);
  float len = length(v); vec2 ndc; float px; vR = 0.;
  if (uMode==2){ vec3 d=v/len; float th=acos(clamp(d.y,-1.,1.)); if (th>uDome.x){ gl_Position=vec4(2.,2.,2.,1.); gl_PointSize=0.; vCol=vec4(0.); return; }
    float phi=atan(d.z,d.x)+uDome.y; float rr=th/uDome.x; rr*=1.+uDome.z*rr*rr+uK2*rr*rr*rr*rr; rr*=uDome.w; ndc=rr*vec2(cos(phi),sin(phi)); if (uMirror>.5) ndc.x=-ndc.x; ndc+=uDomeC; vR=rr; px = S*uPxScale/len*(2.4-1.4*smoothstep(0.,1.,rr)); }
  else if (uMode==1){ float az=atan(v.x,v.z); float el=atan(v.y,length(v.xz)+1e-5); if (abs(az)>uWide.x){ gl_Position=vec4(2.,2.,2.,1.); gl_PointSize=0.; vCol=vec4(0.); return; } ndc=vec2(az/uWide.x, el/uWide.y); px=S*uPxScale/len; }
  else { if (v.z<.2){ gl_Position=vec4(2.,2.,2.,1.); gl_PointSize=0.; vCol=vec4(0.); return; } float t=tan(uFov*.5); ndc=vec2(v.x/(v.z*t*uAspect), v.y/(v.z*t)); px=S*uPxScale/v.z; }
  float depthF = exp(-len*.006*(1.-.5*uP.z*.0)); gl_Position=vec4(ndc, clamp(len/300.,0.,1.)*2.-1., 1.);
  float spx = max(px, 2.4); gl_PointSize = clamp(spx, 1., uPointMax); float fadeSz = clamp((px*px)/(2.4*2.4), 0.12, 1.);
  vec3 col = hueRot(C, uHue, uSat);
  vCol = vec4(col, A*uWeight*fadeSz*depthF*2.2);
}`;
const FRAG = COMMON + `
in vec4 vCol; in float vR; out vec4 o;
uniform float uContrast, uGamma;
void main(){ vec2 q=gl_PointCoord*2.-1.; float d=dot(q,q); if(d>1.) discard; float a=pow(1.-d,2.2);
  float mask = (uMode==2) ? smoothstep(1., 1.-max(uMaskSoft,1e-3), vR/ max(uDome.w,1e-3)) : 1.;
  vec3 c = vCol.rgb*a*vCol.a*uGain*mask; c = pow(c, vec3(1./max(uGamma,.2))); c = (c-.0)*uContrast; o = vec4(c,1.); }`;
const QUAD_V = `#version 300 es
void main(){ vec2 p=vec2(float((gl_VertexID<<1)&2), float(gl_VertexID&2)); gl_Position=vec4(p*2.-1.,0.,1.); }`;
/* Fundo + calibração: fragment em tela cheia; usa a mesma geometria (fisheye real/panorama/perspectiva) para devolver a direção do raio. */
const BG_F = COMMON + `
uniform vec2 uRes, uOrg; uniform vec3 uBG0, uBG1; uniform float uBgAmt, uCal, uEnergy; out vec4 o;
bool ray(vec2 ndc, out vec3 d, out float rr){ rr=0.; if(uMode==2){ vec2 p=ndc-uDomeC; if(uMirror>.5) p.x=-p.x; p/=uDome.w; float r=length(p); rr=r; if(r>1.){ return false; } float r0=r; for(int i=0;i<8;i++){ float f=r0*(1.+uDome.z*r0*r0+uK2*r0*r0*r0*r0)-r; r0-=f/(1.+3.*uDome.z*r0*r0+5.*uK2*r0*r0*r0*r0); }
    float th=r0*uDome.x, ph=atan(p.y,p.x)-uDome.y; d=vec3(sin(th)*cos(ph),cos(th),sin(th)*sin(ph)); return true; }
  else if(uMode==1){ float az=ndc.x*uWide.x, el=ndc.y*uWide.y; d=vec3(sin(az)*cos(el),sin(el),cos(az)*cos(el)); return true; }
  else { float t=tan(uFov*.5); d=normalize(vec3(ndc.x*t*uAspect, ndc.y*t, 1.)); return true; } }
float ln(float v, float s, float w){ float x=abs(fract(v/s+.5)-.5)*s; return 1.-smoothstep(w*.5,w*.5+1.2,x); }
void main(){ vec2 ndc=((gl_FragCoord.xy-uOrg)/uRes)*2.-1.; vec3 d; float rr; bool ok=ray(ndc,d,rr); if(!ok){ o=vec4(0.,0.,0.,1.); return; }
  vec3 c=vec3(0.);
  if (uCal<.5){ float h=d.y*.5+.5; c = mix(uBG0,uBG1,pow(1.-abs(d.y),2.))*uBgAmt*(.7+.6*uEnergy); }
  else { float ppd = (uMode==2)? (uRes.y*.5*uDome.w/(uDome.x*57.2958)) : uRes.y/ (uFov*57.2958); float th=acos(clamp(d.y,-1.,1.))*57.2958; float az=atan(d.z,d.x)*57.2958;
    if (uCal<1.5){ // grade: lat/long a cada 15°, linhas fortes a 45°/90°
      float g = max(ln(th,15.,1.2), ln(az,15.,1.2)*smoothstep(1.,4.,th)); float G=max(ln(th,45.,2.4), ln(az,90.,2.4)*smoothstep(1.,4.,th)); c=vec3(.5,.7,1.)*g*.7+vec3(1.,.75,.2)*G; if(uMode==2 && rr>.995) c=vec3(1.,.15,.15); }
    else if (uCal<2.5){ c=vec3(1.)*ln(th,10.,1.6)*.8 + vec3(1.,.7,.2)*ln(th,30.,2.6); c+=vec3(.2,1.,.5)*max(ln(ndc.x,2.,2.),ln(ndc.y,2.,2.)); if(rr>.995) c=vec3(1.,.15,.15); }
    else if (uCal<3.5){ // pontos de referência (zênite, 4 cardeais a 45° e a 80°) e cruz central
      c=vec3(.05)+vec3(.2,1.,.5)*max(ln(ndc.x,2.,2.),ln(ndc.y,2.,2.))*.6; for(int i=0;i<9;i++){ float t= i==0?0.: (i<5?45.:80.); float a = float(i%4)*PI*.5; vec3 pd = vec3(sin(t*.017453)*cos(a), cos(t*.017453), sin(t*.017453)*sin(a)); float dd=acos(clamp(dot(d,pd),-1.,1.))*57.2958; c+=vec3(1.,.9,.3)*(1.-smoothstep(1.5,2.5,dd)); } }
    else { float s=floor(az/360.*8.+4.); float ramp=floor((th/90.)*10.)/10.; c = (uCal<4.5)? vec3(ramp) : vec3(float(mod(s,2.)==0.), float(mod(s,3.)==0.), float(mod(s,5.)==0.)); }
  }
  o=vec4(c,1.); }`;
/* Pós: multi-projeção — cada projetor amostra a cúpula (FBO quadrada) por mapeamento afim + k1 e aplica mistura de bordas (edge blend) e gamma. */
const MP_F = `#version 300 es
precision highp float; uniform sampler2D uTex; uniform vec2 uRes, uOrg; uniform vec4 uMap; uniform float uRot, uK1; uniform vec4 uEdge; uniform float uEdgeGamma, uBlack, uSrcBright; out vec4 o;
void main(){ vec2 p=(gl_FragCoord.xy-uOrg)/uRes; vec2 q=(p-.5)*2.; float r=length(q); q*=1.+uK1*r*r; float c=cos(uRot), s=sin(uRot); q=vec2(c*q.x-s*q.y, s*q.x+c*q.y); vec2 uv=uMap.xy+q*uMap.zw*.5;
  vec3 col = (uv.x<0.||uv.x>1.||uv.y<0.||uv.y>1.)? vec3(0.) : texture(uTex,uv).rgb*uSrcBright;
  float eL = uEdge.x>0. ? smoothstep(0.,uEdge.x,p.x):1., eR = uEdge.y>0. ? smoothstep(0.,uEdge.y,1.-p.x):1., eB = uEdge.z>0. ? smoothstep(0.,uEdge.z,p.y):1., eT = uEdge.w>0. ? smoothstep(0.,uEdge.w,1.-p.y):1.;
  float w = pow(eL*eR*eB*eT, uEdgeGamma); o=vec4(col*w+vec3(uBlack),1.); }`;
return { VERT, FRAG, QUAD_V, BG_F, MP_F };
})();
if (typeof module === 'object' && module.exports) module.exports = ZShaders;
