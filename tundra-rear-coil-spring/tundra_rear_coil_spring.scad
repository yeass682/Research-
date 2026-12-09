// Toyota Tundra (2022+, XK70) rear coil spring - parametric model
// Units: mm. Dimensions are estimates, not Toyota part data; measure your
// spring and edit the values below.
//
// Render: F6 in OpenSCAD, then File > Export > STL / STEP.

wire_d      = 14.5;   // wire diameter
mean_D      = 115;    // mean coil diameter (OD - wire_d)
active      = 6;      // active coils
end_turns   = 1;      // closed transition turns at each end
free_len    = 400;    // free length (uncompressed)
ground_ends = true;   // grind ends flat
steps_per_turn = 48;  // smoothness

total = active + 2*end_turns;
// active pitch so the centreline spans free_len - wire_d
p_act = (free_len - 2*wire_d) / (active + end_turns);

function smooth(t) = t*t*(3 - 2*t);
function pitch(u) =
    let(e = min(u, total - u))
    e >= end_turns ? p_act
                   : wire_d + (p_act - wire_d) * smooth(e / end_turns);

N  = ceil(total * steps_per_turn);
du = total / N;

// cumulative height along the helix
function zs(i, acc=[wire_d/2], z=wire_d/2) =
    i >= N ? acc
           : let(zn = z + pitch((i + 0.5) * du) * du) zs(i + 1, concat(acc, [zn]), zn);
Z = zs(0);
scale_z = (free_len - wire_d) / (Z[N] - wire_d/2);

function pt(i) = let(a = i * du * 360)
    [mean_D/2 * cos(a), mean_D/2 * sin(a), wire_d/2 + (Z[i] - wire_d/2) * scale_z];

module coil() {
    for (i = [0 : N - 1])
        hull() {
            translate(pt(i))     sphere(d = wire_d, $fn = 16);
            translate(pt(i + 1)) sphere(d = wire_d, $fn = 16);
        }
}

if (ground_ends)
    // build slightly long, then grind a quarter wire off each end so the
    // finished spring still measures free_len with flat bearing faces
    translate([0, 0, -wire_d/4]) intersection() {
        scale([1, 1, (free_len + wire_d/2) / free_len]) coil();
        translate([0, 0, wire_d/4 + free_len/2])
            cube([mean_D + 2*wire_d, mean_D + 2*wire_d, free_len], center = true);
    }
else
    coil();

// Rate check (printed to console): k = G d^4 / (8 D^3 n)
G = 79300; // N/mm^2
k = G * pow(wire_d, 4) / (8 * pow(mean_D, 3) * active);
echo(str("Spring rate: ", k, " N/mm  (", k * 5.71015, " lb/in)"));
echo(str("Solid height approx: ", wire_d * (active + 3), " mm"));
