#ifdef GL_FRAGMENT_PRECISION_HIGH
precision highp float;
#else
precision mediump float;
#endif

uniform sampler2D uTex;
uniform vec2  uRes;      // canvas size in px
uniform vec2  uTexSize;  // (imageAspect, 1.0)
uniform float uTime;     // seconds, continuous
uniform float uZ;        // eased shot progress 0..1
uniform float uMist;     // mist intensity multiplier
uniform float uBlur;     // motion-blur trail length in shot-progress units
uniform float uDir;      // +1 forward, -1 backward (ping-pong)

varying vec2 vUv;

float hash21(vec2 p){
  p = fract(p * vec2(123.34, 456.21));
  p += dot(p, p + 45.32);
  return fract(p.x * p.y);
}

float vnoise(vec2 p){
  vec2 i = floor(p);
  vec2 f = fract(p);
  vec2 u = f * f * (3.0 - 2.0 * f);
  float a = hash21(i);
  float b = hash21(i + vec2(1.0, 0.0));
  float c = hash21(i + vec2(0.0, 1.0));
  float d = hash21(i + vec2(1.0, 1.0));
  return mix(mix(a, b, u.x), mix(c, d, u.x), u.y);
}

float fbm(vec2 p){
  float v = 0.0;
  float a = 0.5;
  for (int i = 0; i < 4; i++){
    v += a * vnoise(p);
    p = p * 2.03 + vec2(31.7, 17.3);
    a *= 0.5;
  }
  return v;
}

// screen uv -> texture coordinate of the "cover" (centre-cropped) image
vec2 coverUv(vec2 uv){
  float ra = uRes.x / uRes.y;
  float s  = max(ra / uTexSize.x, 1.0);
  vec2 q = vec2(uv.x * ra, uv.y);
  return (q - vec2(ra * 0.5, 0.5)) / (uTexSize * s) + 0.5;
}

// 2.5D dolly: near rows scale faster than the horizon -> parallax
vec2 camera(vec2 tc, float z){
  float d  = clamp((0.66 - tc.y) / 0.66, 0.0, 1.0);      // 0 = far, 1 = near
  float sc = 1.0 + z * mix(0.10, 0.50, pow(d, 1.4));
  vec2  c  = vec2(0.50, 0.56);                            // expansion centre
  vec2  p  = c + (tc - c) / sc;

  p.y -= 0.085 * z;   // pitch down: horizon rises, more of the valley fills the frame
  p.x -= 0.022 * z;   // slight drift to the right, along the river

  // gentle drone float (handheld-ish breathing)
  float t = uTime;
  p += vec2(sin(t * 0.63) * 0.0016 + sin(t * 1.71) * 0.0005,
            cos(t * 0.47) * 0.0013);
  return p;
}

vec3 tapColor(vec2 p){
  p = clamp(p, vec2(0.0015), vec2(0.9985));
  vec2 dir = p - 0.5;
  float r = length(dir);
  float ca = 0.0022 * smoothstep(0.15, 0.85, r * 1.35);  // chromatic aberration at the edges
  dir = r > 1e-4 ? dir / r : vec2(0.0);
  vec3 c;
  c.r = texture2D(uTex, p + dir * ca).r;
  c.g = texture2D(uTex, p).g;
  c.b = texture2D(uTex, p - dir * ca).b;
  return c;
}

float riverY(float x){
  return 0.015 + 0.68 * smoothstep(0.48, 0.98, x);
}

void main(){
  vec2 uv = vUv;
  vec2 tc = coverUv(uv);
  float z = uZ;

  // ---- motion blur along the dolly path -------------------------------
  vec3 col = vec3(0.0);
  for (int i = 0; i < 5; i++){
    float f = float(i) / 4.0;
    float zz = max(z - uBlur * uDir * f, 0.0);
    col += tapColor(camera(tc, zz));
  }
  col /= 5.0;

  // ---- aerial perspective: distance haze -------------------------------
  float depth = clamp((tc.y - 0.45) / 0.55, 0.0, 1.0);
  col = mix(col, vec3(0.98, 0.93, 0.85), depth * depth * 0.16);

  // ---- mist billowing over the river ----------------------------------
  float band   = 0.0;
  float valley = smoothstep(0.26, 0.46, tc.y) * (1.0 - smoothstep(0.62, 0.78, tc.y));
  {
    float q = (tc.y - riverY(tc.x)) / 0.135;
    band = exp(-q * q);
  }
  float leftF = smoothstep(0.10, 0.50, tc.x);
  float m = clamp(band * 1.05 + valley * 0.22, 0.0, 1.0) * leftF;

  if (m > 0.004){
    float t = uTime;
    vec2 np = tc * vec2(5.0, 8.0);
    // drifting + slowly swirling coordinates => the fog billows instead of sliding
    vec2 drift = vec2(t * 0.20 + 0.55 * sin(t * 0.29),
                     -t * 0.05 + 0.45 * sin(t * 0.21 + 1.7));
    float n1 = fbm(np + drift);
    float n2 = fbm(np * 2.4 - drift * 0.6 + 37.0 + vec2(0.0, t * 0.09));
    float n  = n1 * 0.80 + n2 * 0.32;
    float mist = smoothstep(0.15, 0.42, n);
    float breathe = 0.80 + 0.20 * sin(t * 0.5 + 1.3);
    float a = m * mist * 0.68 * breathe * uMist;
    vec3 mistCol = mix(vec3(1.00, 0.96, 0.88), vec3(0.92, 0.94, 0.95),
                       smoothstep(0.25, 0.80, tc.x));
    col = mix(col, mistCol, clamp(a, 0.0, 0.85));
  }

  // ---- sun glow --------------------------------------------------------
  {
    vec2 dv = (tc - vec2(0.105, 0.795)) * vec2(uTexSize.x, 1.0);
    float sd = length(dv);
    float pulse = 0.86 + 0.14 * sin(uTime * 0.7);
    float glow = (exp(-sd * sd * 2.6) * 0.20 + exp(-sd * 6.0) * 0.10) * pulse;
    col += vec3(1.0, 0.70, 0.36) * glow;
  }

  // ---- grade ------------------------------------------------------------
  float lum = dot(col, vec3(0.299, 0.587, 0.114));
  col = mix(vec3(lum), col, 1.07);
  col = (col - 0.5) * 1.03 + 0.5;

  // ---- vignette + grain -------------------------------------------------
  vec2 vg = uv - 0.5;
  col *= 1.0 - dot(vg, vg) * 0.62;
  float g = hash21(gl_FragCoord.xy + vec2(fract(uTime * 7.0) * 311.0,
                                          fract(uTime * 3.0) * 197.0)) - 0.5;
  col += g * 0.022;

  gl_FragColor = vec4(clamp(col, 0.0, 1.0), 1.0);
}
