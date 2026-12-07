"""Rescale the T1w of the MNI's NIfTI distribution of MNI305 into TemplateFlow's int16 range.

The MNI's file (``average305_t1_tal_lin.nii`` of ``mni305_lin_nifti.zip``) holds float values
from 0 to about 111. TemplateFlow's copy of January 2022 truncated them to whole numbers before
rescaling them, which left 111 distinct intensities. This rescales the float values instead:
``round(1e4 * x / P99.9(x))``, as int16, on the same grid, with NIfTI sform and qform codes 4.

Usage: python rescale_t1w.py average305_t1_tal_lin.nii tpl-MNI305_T1w.nii.gz
"""

import sys

import nibabel as nb
import numpy as np

src, out = sys.argv[1:3]
im = nb.load(src)
x = im.get_fdata(dtype=np.float64)
data = np.round(1e4 * x / np.percentile(x, 99.9))
assert 0 <= data.min() and data.max() < np.iinfo(np.int16).max

hdr = im.header.copy()
hdr.set_data_dtype(np.int16)
nii = nb.Nifti1Image(data.astype(np.int16), im.affine, hdr)
nii.header.set_slope_inter(1.0, 0.0)
nii.header.set_sform(im.affine, 4)
nii.header.set_qform(im.affine, 4)
nii.header.set_xyzt_units(xyz='mm')
nii.to_filename(out)
