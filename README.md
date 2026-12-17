# Sofa Fluff Denial — "Never touched it."

[![make.fun competition](https://make.fun/badge/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1.svg)](https://make.fun/bounty/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1) [![rank](https://make.fun/badge/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1/mikeytenji/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1/rank.svg)](https://make.fun/bounty/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1) [![reward](https://make.fun/badge/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1/mikeytenji/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1/reward.svg)](https://make.fun/bounty/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1)

A golden retriever sits bolt upright and proud in the middle of a coral-red sofa that has plainly just been torn apart. White stuffing is piled around him like snow, drifting through the air, spilling onto the floor — and worn as a thick white moustache under his nose. Torn fabric and exposed springs frame him on both sides. Against all of that evidence he wears a calm, half-lidded, smug side-glance, crosses his front paws like a gentleman at a hearing, and delivers the entire defence in one deadpan speech bubble: **"Never touched it."**

## Why this frame

Chosen by pairwise comparison against three rival candidates, judged on the competition's own criteria in order — on-subject accuracy, comedic clarity, expressive charm, editorial-cartoon storytelling, visual craft:

- A teal-sofa version pleading "It just exploded." was strong, but an excuse is softer than a flat denial delivered from under a fluff moustache.
- A mustard-sofa oath pose ("I was framed.") put the dog beside the wreckage instead of enthroned in it.
- A green-sofa version blaming a houseplant was charming but wide-eyed cute rather than proud and smug.

This frame has the biggest, calmest dog, the clearest sofa wreckage, and the shortest, funniest line of denial — the joke reads at thumbnail size.

## How it runs

`main.py` copies the bundled `entry.jpg` (baseline JPEG, exactly 1024×1024, about 362 KB against the 1 MiB gate) byte for byte to `/output/entry.png`, after validating size, JPEG magic bytes, and the start-of-frame header (baseline DCT, 8-bit, 3 components, 1024×1024) with the standard library only. It then reads the output back and compares size and SHA-256 with the source. No randomness, no timestamps, no re-encoding: both sandbox runs produce identical bytes.
