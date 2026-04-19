# Mechanics — quick reference

## Sign conventions (pick at the start, state it in the reply)

- 1D: positive = right (or up). Stick with one choice through the problem.
- Rotation: positive = counterclockwise, right-hand rule.
- Inclines: positive = up the slope.
- Gravity: `g = 10 m/s²` unless the problem says 9.8.

## Pseudo-forces

In a frame accelerating at `a_frame`, add `F_pseudo = -m·a_frame` on every object. Lift accelerating up at `a`: apparent weight = `m(g + a)`.

## Rotational analogues

| Translation | Rotation |
|---|---|
| m | I |
| F | τ = r × F |
| p = mv | L = Iω |
| KE = ½mv² | KE = ½Iω² |
| F = ma | τ = Iα |

Parallel-axis: `I = I_cm + Md²`.

Common I's:
- Rod about end: ML²/3; about center: ML²/12
- Solid sphere (diameter): 2MR²/5
- Hollow sphere: 2MR²/3
- Solid cylinder (axis): MR²/2
- Ring (axis): MR²
- Disc (axis): MR²/2

## SHM

- ω = √(k/m) for spring; √(g/L) for pendulum.
- E = ½kA²; x = A sin(ωt + φ); a = −ω²x.
- Springs in series: 1/k = 1/k₁ + 1/k₂. Parallel: k = k₁ + k₂.

## Gravitation

- Escape: v_e = √(2gR) = √(2GM/R).
- Orbital at height h: v = √(GM/(R+h)).
- Kepler: T² ∝ r³.
- PE: U = −GMm/r.
