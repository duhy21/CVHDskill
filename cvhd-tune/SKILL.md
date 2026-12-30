---
name: cvhd-tune
description: Diagnose and tune custom PLUMED CVHD with LAMMPS ReaxFF, especially CH4 dehydrogenation on Ni. Compare bias, resets, hydrogen exchange and surface proximity. Use for CVHD parameter choices and trajectory audits, not generic metadynamics or automatic kinetic extrapolation.
---

# CVHD parameter diagnosis

Read [the calibration notes](references/calibration.md) before proposing values. Reply in the user's language.

1. Establish the target observable. For methane on Ni report distinct starting carbons that lose H near Ni and retain fewer than four H at the endpoint. Also report transient losses, complete dehydrogenation and distant events separately. Ask if the user needs kinetic inference or exploratory pathways when that affects the recommendation.
2. Check the actual log against inputs. Record atom map, force field, thermostat groups and temperatures, seed, timestep, production start, output stride, density and run length. Verify initial carbon and H groups against atom types. Never infer molecule index from contiguous IDs. Separate archived runs from edited inputs.
3. For matching formats run `python scripts/audit.py RUN --dt-fs 0.05 --sigma 0.015` from this skill folder with actual values. Check the format contract below first. If incompatible, explain which fields differ and adapt the analysis explicitly. Do not overwrite data. Compare equal integration windows. Inspect the departing H and neighbouring frames before claiming a reaction mechanism.
4. Compare the fractions of saved frames with saturated CV and suppressed deposition, reset counts, bias and group temperatures. If force files exist, align by time, exclude zero-total-force frames from force shares and distinguish generalized force from atomic force or work. Compare near-contact samples to gas-phase samples before attributing failures to competition.
5. Propose one controlled contrast with a numerical calculation, a predicted observable, a failure criterion and a cost. Keep the user's bias architecture unless explicitly asked to redesign it. Edit only requested files. Preserve backups and verify all labels and repeated settings. Never equate a reset with a reaction or an acceleration output with validated physical time.

## Audit contract

Use a single uninterrupted global CVHD run with uniform sampling. Require colvar time in fs from absolute step zero, matching production endpoints, fields time/cv/mtd.bias/mtd.event, and a complete earlier frame in bonds_1000.reaxc. Check actual bond-order reporting threshold. Require fixed atom types 1 C, 2 H, 3–6 substrate, 6 Ni, initially methane only as carbon source. Require dumpreaxc_1000.lammpstrj with orthogonal pp pp pp box, id type x y z in Å and matching event steps.

JSON keys are carbon atom IDs. first and since are absolute steps for first H count below four and start of the final uninterrupted deficit. Null since indicates recovery. Distances use the minimum image. Check for right censoring and short-lived threshold crossings. Report threshold sensitivity. The script does not detect unsampled recrossings or certify catalysis.
