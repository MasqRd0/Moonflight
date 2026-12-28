<script type="text/plain" id="baseVS">#version 300 es
precision highp float;
layout(location=0) in vec3 point;
layout(location=1) in vec4 pigment;
layout(location=2) in vec3 axis;
uniform mat4 clipMatrix;
uniform mat3 normalMatrix;
uniform vec4 sectionPlane;
out float clipping;
uniform vec2 shapeFactor;
uniform float sizeFactor;
uniform vec2 lensDepth;
out vec3 vCoord;
out vec3 tint;
out vec3 bary;
out vec3 nSmooth;
flat out int edgeMask;
void main(){
  vec4 p=clipMatrix*vec4(point,1.);
  gl_Position=p;
  clipping=dot(sectionPlane,vec4(point,1.));
  vCoord=vec3(p.xy*shapeFactor,lensDepth.y>0.?-p.w:-p.z*sizeFactor);
  nSmooth=normalMatrix*axis;
  tint=pigment.rgb*1.32;
  edgeMask=int(round(pigment.w*65535.));
  int n=gl_VertexID%3;
  bary=vec3(n==0?1.:0.,n==1?1.:0.,n==2?1.:0.);
}</script>
<script type="text/plain" id="baseFS">#version 300 es
precision highp float;
precision highp int;
layout(location=0) out vec4 baseColor;
layout(location=1) out vec4 attributes;
in float clipping;
uniform vec2 lensDepth;
in vec3 vCoord;
in vec3 tint;
in vec3 bary;
in vec3 nSmooth;
flat in int edgeMask;
uniform int partId;
uniform int material;
uniform int shade;
uniform int highlightId;
void main(){
  vec3 plane=cross(dFdx(vCoord),dFdy(vCoord));
  vec3 n=plane*inversesqrt(max(1.e-35,dot(plane,plane)));
  if((edgeMask&8)!=0 && dot(nSmooth,nSmooth)>1.e-8){
    n=normalize(nSmooth);
    if(n.z<0.)n=-n;
  }
  vec3 width=max(fwidth(bary),vec3(0.0000001));
  vec3 d=abs(bary)/width;
  if((edgeMask&1)==0)d.x=4.;
  if((edgeMask&2)==0)d.y=4.;
  if((edgeMask&4)==0)d.z=4.;
  float edge=1.-smoothstep(.08,1.12,min(d.x,min(d.y,d.z)));
  float sliceWeight=1.-smoothstep(.1,1.62,abs(clipping)/max(1.e-10,fwidth(clipping)));
  if(clipping>0.)discard;
  // Use logarithmic depth in the perspective camera to resolve fine trims on distant facades.
  gl_FragDepth=lensDepth.y>0.?log2(max(1.,-vCoord.z*lensDepth.x))*lensDepth.y:gl_FragCoord.z;
  float metal=material==0?.245:material==1?.88:.55;
  float sat=material==0?.50:material==1?.72:.505;
  vec3 paint=min(pow(max(tint,vec3(0)),vec3(.7))*.87,vec3(.91));
  vec3 raw=mix(vec3(.468,.533,.608),paint,sat);
  float l=max(0.,dot(n,normalize(vec3(-.46,.66,.59))));
  float r=max(0.,dot(n,normalize(vec3(.777,.525,-.27))));
  float bounce=max(0.,dot(n,normalize(vec3(.18,-.75,.31))));
  if(shade==1){raw=vec3(.699,.733,.781);metal=.11;}
  float visibility=.685+.044*n.z+.432*l+.125*bounce+.09*r;
  vec3 c=raw*visibility+l*vec3(.116,.087,.063)+r*vec3(.085,.125,.164);
  vec3 h=reflect(vec3(0.,0.,-1.),n);
  float p=pow(max(dot(h,normalize(vec3(-.35,.68,.58))),0.),18.);
  float q=pow(max(dot(h,normalize(vec3(.71,.33,.526))),0.),33.);
  c+=metal*(vec3(.18,.16,.135)*p+vec3(.138,.197,.23)*q);
  if(material==2 && shade!=1)c=mix(c,clamp(vec3(.259,.271,.290)+.678*tint,vec3(.1),vec3(.966)),.465);
  float rim=pow(1.-clamp(n.z,0.,1.),4.);
  c+=rim*vec3(.033,.041,.047);
  if(highlightId==partId)c=mix(c,vec3(.83,.542,.227)*(.653+.455*l+.107*n.z),.34);
  baseColor=vec4(mix(min(vec3(.976),c),vec3(.993,.713,.331),sliceWeight),edge);
  attributes=vec4(float(partId&255)/255.,float(partId>>8)/255.,n.xy*.5+.5);
}</script>
<script type="text/plain" id="endVS">#version 300 es
precision highp float;
out vec2 uv;
void main(){
  vec2 a=vec2(gl_VertexID==1?2.:0.,gl_VertexID==2?2.:0.);
  gl_Position=vec4(a*2.-1.,0.,1.);
  uv=a;
}</script>
<script type="text/plain" id="endFS">#version 300 es
precision highp float;
precision highp int;
precision highp sampler2D;
in vec2 uv;
out vec4 pixel;
uniform sampler2D baseTex;
uniform sampler2D attrTex;
uniform sampler2D zTex;
uniform float depthScale;
uniform float logSpan;
float dzPx(float z,float d){return (logSpan>0.?1.-exp2((d-z)*logSpan):z-d)*depthScale;}
uniform int shadeMode;
uniform int highlightId;
uniform int taps;
uniform vec2 pitch;
uniform float aa;
int findID(vec4 data){return int(data.x*255.+.5)+int(data.y*255.+.5)*256;}
vec3 surface(vec2 uv0){
  return mix(vec3(.106,.147,.201),vec3(.28,.353,.445),.13+.87*clamp(1.-1.08*length((uv0-vec2(.49,.47))*vec2(.887,1.285)),0.,1.));
}
void main(){
  float z=texture(zTex,uv).r;
  vec4 attrs=texture(attrTex,uv);
  int current=findID(attrs);
  if(current==0){pixel=vec4(surface(uv),1.);return;}
  vec4 color=texture(baseTex,uv);
  vec2 norm=attrs.zw*2.-1.;
  vec3 n=vec3(norm,sqrt(max(0.,1.-dot(norm,norm))));
  // Estimate contact occlusion at four scales in camera space.
  float shadow=0.;
  float cavity=0.;
  float outline=0.;
  const mat2 rotation=mat2(-.73736888,.675490294,-.675490294,-.73736888);
  vec2 axis=vec2(.748,.664);
  for(int i=0;i<24;i++){
    if(i>=taps)break;
    float f=float(i)/float(taps);
    float radius=(1.7+f*f*39.)*aa;
    vec2 off=round(axis*radius);
    vec2 st=uv+off*pitch;
    axis=rotation*axis;
    float d=texture(zTex,st).x;
    float dz=dzPx(z,d);
    vec3 delta=vec3(off,dz);
    float len2=dot(delta,delta);
    float w=dot(n,delta)*inversesqrt(max(.003,len2));
    float occ=max(0.,w-.069)/(1.+.0039*len2/(aa*aa));
    if(d<.999999)shadow+=occ;
  }
  vec2 dirs[4]=vec2[](vec2(-1.,0.),vec2(1.,0.),vec2(0.,1.),vec2(0.,-1.));
  for(int j=0;j<4;j++){
    vec2 off=dirs[j]*max(1.,floor(aa*.88));
    vec2 st=uv+off*pitch;
    vec4 ot=texture(attrTex,st);
    float dob=texture(zTex,st).x;
    if(abs(dzPx(z,dob))>8.||findID(ot)!=current)outline+=.25;
    if(abs(dzPx(z,dob))<4.5)cavity+=.25*length(ot.zw-attrs.zw);
  }
  float visibility=clamp(1.-1.69*shadow/float(taps),.40,1.);
  vec3 c=color.rgb*visibility*(1.-min(.133,cavity*.39));
  c*=1.-.175*outline;
  if(shadeMode==2)c=mix(c,vec3(.04,.076,.098),.809*color.a);
  if(highlightId==current)c=mix(c,vec3(1.,.826,.493),.87*smoothstep(0.,.35,outline));
  pixel=vec4(c,1.);
}</script>
<script type="text/plain" id="hitFS">#version 300 es
precision highp float;
precision highp int;
precision highp sampler2D;
uniform sampler2D mapZ;
uniform ivec2 texelXY;
out vec4 hit;
void main(){
  // Encode the calibrated logarithmic depth at one fragment. WebGL forbids direct depth readback.
  highp float d=texelFetch(mapZ,texelXY,0).r;
  uint v=uint(min(floor(d*16777215.+.5),16777215.));
  hit=vec4(float(v&255u),float((v>>8)&255u),float(v>>16),255.)/255.;
}</script>
