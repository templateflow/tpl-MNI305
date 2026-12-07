"""Store the T1w of the MNI's NIfTI distribution of MNI305 as int16 with a scaling slope.

The MNI's file (``average305_t1_tal_lin.nii`` of ``mni305_lin_nifti.zip``) holds float values
from 0 to 110.818. Its MINC original stores each transverse slice as bytes with its own scale
(``byte image(zspace, yspace, xspace)`` with ``image-min`` and ``image-max`` per slice), so each
slice has at most 256 levels. TemplateFlow's copy of January 2022 truncated the values to whole
numbers before rescaling them, which left 111 distinct intensities.

This stores ``round(x / slope)`` as int16, with ``scl_slope = max(x) / 32767`` and ``scl_inter``
0: readers get the MNI's values within ``slope / 2`` (0.0017), no two values of a slice merge,
and the stored background stays 0. Same grid, NIfTI sform and qform codes 4, units mm.

Usage: python rescale_t1w.py average305_t1_tal_lin.nii tpl-MNI305_T1w.nii.gz
"""

import sys

import nibabel as nb
import numpy as np

src, out = sys.argv[1:3]
im = nb.load(src)
x = im.get_fdata(dtype=np.float64)
slope = x.max() / np.iinfo(np.int16).max
data = np.round(x / slope)
assert 0 <= data.min() and data.max() <= np.iinfo(np.int16).max

hdr = im.header.copy()
hdr.set_data_dtype(np.int16)
nii = nb.Nifti1Image(data.astype(np.int16), im.affine, hdr)
nii.header.set_slope_inter(slope, 0.0)
nii.header.set_sform(im.affine, 4)
nii.header.set_qform(im.affine, 4)
nii.header.set_xyzt_units(xyz='mm')
nii.to_filename(out)
