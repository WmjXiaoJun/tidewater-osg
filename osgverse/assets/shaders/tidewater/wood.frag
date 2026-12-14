#version 330

in vec3 vWorld;
in vec3 vNormal;
in vec4 vColor;
in vec3 vUv;

out vec4 fragColor;

void main()
{
    vec3 N = normalize(vNormal);
    vec3 albedo = vColor.rgb;
    vec3 V = normalize(eyePos - vWorld);

    if (vUv.z > 4.5)
    {
        // Netting (material 5): a thin sheet. It is a shadow caster, and a surface 4 mm thick that
        // both casts and receives the same shadow map breaks into a triangular acne pattern, which
        // at the stall's 2-5 m is far more visible than the shadow it is supposed to receive. So
        // the net takes direct sun unshadowed and keeps the ambient/ground bounce terms.
        float ndlN = max(dot(N, sunDir), 0.0);
        vec3 c = albedo * (twSkyAmbient(N) + sunColor * ndlN * TW_INV_PI);
        // M1-E (agreed with m1-light): twGroundBounce is irradiance/PI, so it multiplies the
        // albedo like the reference's `hookBounce * diffuseColor`; adding it as radiance put a
        // white fill on dark down-facing planks.
        c += albedo * twGroundBounce(N) * twCloudShadow(vWorld);
        c += twLocalLights(vWorld, N, V, albedo, 0.85);
        fragColor = vec4(twFog(c, vWorld, fogDensity), 1.0);
        return;
    }

    if (vUv.z < 0.5)
    {
        // Timber. Rings run with the board, so the noise is stretched along u and tight across v.
        float grain = twFbm(vec2(vUv.x * 0.55, vUv.y * 22.0), 4);
        float rings = 0.5 + 0.5 * sin(vUv.y * 78.0 + grain * 9.0);
        float fibre = twFbm(vec2(vUv.x * 0.35, vUv.y * 120.0), 2);
        albedo *= 0.80 + 0.28 * grain;
        albedo *= 0.93 + 0.12 * rings;
        albedo *= 0.95 + 0.10 * fibre;

        // Deck planks are painted, not modelled: one plane avoids each board shadowing the next at
        // a 27-degree sun. Plank width 25 cm with a 6 mm gap, tone per board from the row index.
        if (N.z > 0.5)
        {
            float row = vWorld.y / 0.252;
            float f = fract(row);
            float gap = smoothstep(0.0, 0.055, f) * smoothstep(1.0, 0.945, f);
            float tone = 0.84 + 0.30 * twHash(vec2(floor(row), 17.3));
            albedo *= tone * mix(0.28, 1.0, gap);
        }
        // Weathering: the upper faces silver out, the sides keep their tar.
        albedo = mix(albedo, albedo * vec3(1.05, 1.02, 0.98), smoothstep(0.4, 1.0, N.z));
    }
    else if (vUv.z < 1.5)
    {
        // Painted boards: faint brush streaks, no grain.
        float n = twFbm(vec2(vUv.x * 0.9, vUv.y * 9.0), 3);
        albedo *= 0.92 + 0.16 * n;
    }
    else
    {
        // Corrugated roof: stripes across the sheets, a little rust in the valleys.
        float s = 0.5 + 0.5 * sin(vUv.y * 34.0);
        float rust = smoothstep(0.55, 0.95, twFbm(vWorld.xy * 0.65 + 4.1, 3));
        albedo *= 0.86 + 0.22 * s;
        albedo = mix(albedo, vec3(0.20, 0.085, 0.045), rust * 0.45);
    }

    float ndl = max(dot(N, sunDir), 0.0);
    vec3 skyIrr = twSkyAmbient(N);
    vec3 ambient = skyIrr;

    float sh = sampleShadow(vWorld, N, ndl);
    // No cloud shadow on direct light: the reference's planks are shadowed only by the sun shadow
    // map, and the deck reaches them through the ground bounce below (GroundBounce.js:148).
    vec3 color = albedo * (ambient * mix(0.92, 1.0, sh) + sunColor * ndl * TW_INV_PI * sh);
    // M1-E (agreed with m1-light): ground bounce is irradiance/PI -> multiply the albedo
    // (reference lighting.js: `acc.indirectDiffuse += hookBounce(P,N) * diffuseColor`).
    color += albedo * twGroundBounce(N) * twCloudShadow(vWorld);
    color += twLocalLights(vWorld, N, V, albedo, 0.72);

    color = twFog(color, vWorld, fogDensity);
    fragColor = vec4(color, 1.0);
}
