# CH₄/Ni calibration notebook

These rules describe the tested custom GlobalDistortion.cpp, CVHD.cpp and MetaD.cpp logic. Check the local build before transferring them.

## Translate parameters into observables

For tracked original pairs in stretch mode, x=max(0,(r−REF)/REF). Each gᵢ is the local p-norm of x. Feed gᵢ directly to CVHD. The tested zero-input branch returns zero derivatives. An external fractional power can have a singular derivative at zero.

With G=(Σgᵢᴾ)^(1/P), c=CUTOFF, CV=[1−cos(π(G/c)²)]/2 below c and 1 above. For P=8 and nonzero common slope the generalized force ratio is (gᵢ/gⱼ)⁷. A twofold difference gives 128. Diagnose concentration over time before changing P. Changing P also changes G.

Local RESET_MAXDIST acts on gᵢ. Global saturation acts on G. Equal numerical thresholds do not synchronize them. At REF=1.10 Å one dominant bond reaches saturation at approximately 1.705 Å for c=0.55 or 1.760 Å for 0.60. Multiple stretched bonds can reach it earlier. REF_MIN/MAX filter pairs at list construction. NL_STRIDE=0 disables periodic refresh, so reattachment can be missed. Monitor all H separately.

With 0.05 fs steps, RESET_TIME and CVHD_RESETTIME of 2000 correspond to 100 fs. Local sustained distortion schedules a list rebuild. Sustained global saturation clears hills. At SIGMA=0.015 deposition stops at CV≥0.94. Existing hills can still exert force below saturation.

Initial nominal rate = 1000 HEIGHT/(PACE × dt_fs) in kcal/mol/ps for the case units. For positive bias V multiply by exp[−V/(RT(γ−1))], R=0.0019872 kcal/mol/K. γ=BIASFACTOR. At 1000 K and γ=8 the denominator is 13.91 kcal/mol. This rate excludes blocked steps. Bias gradients determine forces. Check transition-region bias and competing pathways before time rescaling.

## Decisions from the pilot runs

- Check separate gas and solid temperatures, neighbour updates and charge equilibration first. A plausible total temperature can mask a cold gas.
- At HEIGHT=1 and c=0.60, changing PACE from 250 to 500 halves nominal input from 80 to 40. Separate 100 ps trials ended with 11 and 6 deficient carbons. Four in the faster trial began sustained original-pair loss far from the solid. Hydrogen exchange complicates this historical metric. Recompute using all H before pooling.
- Splitting 20 molecules into independent biases of height 0.025 gave no observed H loss in one 100 ps run. Equal summed hill heights did not preserve local history. Do not combine individual acceleration averages into a system clock.
- At high distant-loss incidence, test reducing paired thresholds first while holding deposition constant. If saturation is rare, check contact geometry before increasing c. For weak deposition with few distant events test a single PACE change. Reject a gain confined to distant events. Compare independent seeds and equal durations at fixed loading. A change from 20 to 50 molecules in the same box multiplies number density by 2.5.

## Recomputed 200 ps comparison

50 methane molecules, 1000 K, 20 ps equilibration, 0.05 fs step, REF 1.10, REF_MIN/MAX 0.8/1.75 Å, local and global P 8, NL_STRIDE 0, both waits 2000, HEIGHT 1, PACE 500, SIGMA 0.015, BIASFACTOR 8. Bond reporting threshold 0.300. Count all H on each carbon.

| Run | c and RESET_MAXDIST | Ever deficient | End deficient | End zero H | Resets | Saturated % | Blocked % |
|---|---:|---:|---:|---:|---:|---:|---:|
|1025|0.60|18|9|6|30|2.00|2.88|
|1029|0.55|15|7|4|29|2.70|5.11|

Among endpoint-deficient carbons, first loss within 3.0 Å of Ni occurred for 6 in each run. At 3.5 Å counts become 6 and 7. At 4.0 Å both are 7. Two in 1025 and none in 1029 first lost H more than 7 Å from the substrate. Intermediate distances remain unclassified at the 3 Å cutoff. One trajectory per condition cannot establish optimality.
