import {
	ShaderMount,
	meshGradientFragmentShader,
	getShaderColorFromString,
	ShaderFitOptions
} from "@paper-design/shaders";

// Paper's mesh gradient samples its grain in object space (uv * 1000), so the grain
// grows with the canvas and turns blotchy at full-screen size. Sample it in screen
// pixels instead, so it stays a fine, even film grain at any size and pixel density.
const GRAIN_UV_ORIGINAL = "vec2 grainUV = uv * 1000.;";
const fragmentShader = meshGradientFragmentShader.includes(GRAIN_UV_ORIGINAL)
	? meshGradientFragmentShader
			.replace(
				"uniform float u_grainOverlay;",
				"uniform float u_grainOverlay;\nuniform float u_pixelRatio;\nuniform float u_grainSize;"
			)
			.replace(GRAIN_UV_ORIGINAL, "vec2 grainUV = gl_FragCoord.xy / (u_pixelRatio * u_grainSize);")
	: meshGradientFragmentShader;

const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)");

/**
 * Mounts the site's animated mesh gradient into `host`, holding still for visitors
 * who prefer reduced motion. `skipSeconds` starts it that much further in. Returns a function that tears it down again.
 */
export function mountMeshGradient(
	host: HTMLElement,
	{
		speed = 0.6,
		skipSeconds = 0,
		uniforms = {}
	}: { speed?: number; skipSeconds?: number; uniforms?: Record<string, number> } = {}
): () => void {
	const currentSpeed = () => (reducedMotion.matches ? 0 : speed);

	const mount = new ShaderMount(
		host,
		fragmentShader,
		{
			// The site's own palette: cream, peach, beige, lavender, mojito
			u_colors: ["#fcfbf7", "#f4ae81", "#f5f0e5", "#ffc9fd", "#e7ffc2"].map(
				getShaderColorFromString
			),
			u_colorsCount: 5,
			u_distortion: 0.8,
			u_swirl: 0.1,
			// grain inside the colour mixing: dissolves the transitions into grain
			u_grainMixer: 0.7,
			// light b/w film grain on top for texture
			u_grainOverlay: 0.18,
			// grain cell size in CSS pixels
			u_grainSize: 0.6,
			u_fit: ShaderFitOptions.cover,
			u_scale: 1.04,
			u_rotation: 0,
			u_originX: 0.5,
			u_originY: 0.5,
			u_offsetX: 0,
			u_offsetY: 0,
			u_worldWidth: 0,
			u_worldHeight: 0,
			...uniforms
		},
		undefined,
		currentSpeed(),
		// start at the look that otherwise appears ~35s in (frame = ms × speed 0.6)
		21000 + skipSeconds * 1000 * speed
	);

	const onMotionChange = () => mount.setSpeed(currentSpeed());
	reducedMotion.addEventListener("change", onMotionChange);
	return () => {
		reducedMotion.removeEventListener("change", onMotionChange);
		mount.dispose();
	};
}
