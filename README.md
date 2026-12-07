# MNI Average Brain (305 MRI) Stereotaxic Registration Model

An average of the T1-weighted MRI scans of 305 young adults, registered linearly to an
approximation of the stereotaxic space of the Talairach and Tournoux atlas, built at the
Montreal Neurological Institute (MNI) by Evans et al. (1992, 1993). It defined the MNI space,
and it is the model to which the MNI's linear registration program `mritotal`
(Collins et al., 1994) registers brains by default
(https://nist.mni.mcgill.ca/mni-average-brain-305-mri/).

## Participants

305 young, normal, right-handed adults (239 men, 66 women; age 23.4 ± 4.1 years), from a
database of MRI scans of volunteers at the MNI, scanned on a Philips Gyroscan 1.5 T:
T1-weighted spin echo, TR 400 ms, TE 30 ms, 64 contiguous transverse slices of 2 mm, on a
256 × 256 matrix (Evans et al., 1993).

## Methods

The average was built in two stages (Evans et al., 1993). First, landmarks identified by hand
on each scan (the anterior and posterior commissures and the extent of the brain) defined a
linear transformation of nine parameters (three translations, three rotations and three scales)
into Talairach space; the scans were resampled, normalized to the same mean intensity and
averaged. Second, each original scan was registered automatically to that first average, by
multi-scale cross-correlation with the same nine parameters (Collins et al., 1994), and the
registered scans were averaged again, which reduced the subjectivity of the landmarks and
sharpened the average. The average was computed on a grid of 256 × 256 × 160 voxels of
0.67 × 0.86 × 0.75 mm, then resampled at 1 mm.

Because the registration is linear, the anatomical differences that remain between brains blur
the average, which is somewhat larger than most individual brains. The MNI notes that its Z
coordinate is about +3.5 mm relative to that of the Talairach atlas.

Colin Holmes made the brain mask semi-automatically. Its holes are filled, so it is one
connected volume that includes non-brain tissue such as the CSF of the ventricles. The MNI's
registration package (`mni_autoreg`) needs the head mask for nonlinear registration.

## Files

The files come from the MNI's NIfTI distribution (`mni305_lin_nifti.zip`). The masks are the
MNI's, stored as uint8. The T1w is stored as int16 with a scaling slope (`scl_slope` 0.00338,
`scl_inter` 0; `scripts/rescale_t1w.py`), so it reads as the MNI's values, 0 to 110.8, within
0.0017. The copy added to TemplateFlow in 2022 had only 111 distinct intensities, because its
values had been truncated to whole numbers before rescaling; it was replaced in December 2026.
The NIfTI sform and qform codes of all three files are 4.

| Files | Content |
|---|---|
| `res-1` `T1w` | The average, at 1 mm (172 × 220 × 156 voxels) |
| `res-1` `desc-brain_mask` | Brain mask, including the CSF of the ventricles |
| `res-2` `desc-head_mask` | Head mask, at 2 mm (86 × 111 × 79 voxels) |

## License

The template is distributed under the MNI's copyright notice (`LicenseRef-HPND-MNI`, in `LICENSE`).

## References

- Collins DL, Neelin P, Peters TM, Evans AC (1994). Automatic 3D intersubject registration of MR
  volumetric data in standardized Talairach space. J Comput Assist Tomogr 18(2):192-205.
  https://doi.org/10.1097/00004728-199403000-00005
- Evans AC, Marrett S, Neelin P, Collins DL, Worsley KJ, Dai W, Milot S, Meyer E, Bub D (1992).
  Anatomical mapping of functional activation in stereotactic coordinate space. NeuroImage
  1(1):43-53. https://doi.org/10.1016/1053-8119(92)90006-9
- Evans AC, Collins DL, Mills SR, Brown ED, Kelly RL, Peters TM (1993). 3D statistical
  neuroanatomical models from 305 MRI volumes. In: IEEE Conference Record, Nuclear Science
  Symposium and Medical Imaging Conference, pp 1813-1817. https://doi.org/10.1109/NSSMIC.1993.373602
