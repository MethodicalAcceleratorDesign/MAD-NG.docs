.. index::
   Constants

*********
Constants
*********

This chapter describes the constants available from the module :mod:`MAD.constant` as floating point double precision variables. 

Numerical Constants
===================

.. index::
   Numerical constants

These numerical constants are provided by the system libraries (double precision). Note that the constant :const:`huge` differs from :const:`math.huge`, which corresponds in fact to :const:`inf`.

=============  =======================  ==========================================
MAD constants  Values                   Description
=============  =======================  ==========================================
:const:`eps`   2.2204460492503131e-16   Smallest representable step near one
:const:`tiny`  2.2250738585072014e-308  Smallest representable (normalized) number
:const:`huge`  1.7976931348623157e+308  Largest representable number
:const:`inf`   inf                      Positive infinity, :math:`1/0`
:const:`nan`   nan                      Not a Number, :math:`0/0` [#f1]_
=============  =======================  ==========================================

Mathematical Constants
======================

.. index::
   Mathematical constants

These mathematical constants are defined in double precision, the values below are displayed with 17 significant digits.

===================  ====================  ====================
MAD constants        Values                Description
===================  ====================  ====================
:const:`e`           2.7182818284590451    :math:`e`
:const:`log2e`       1.4426950408889634    :math:`\log_2(e)`
:const:`log10e`      0.43429448190325182   :math:`\log_{10}(e)`
:const:`ln2`         0.69314718055994529   :math:`\ln(2)`
:const:`ln10`        2.3025850929940459    :math:`\ln(10)`
:const:`lnpi`        1.1447298858494002    :math:`\ln(\pi)`
:const:`pi`          3.1415926535897931    :math:`\pi`
:const:`twopi`       6.2831853071795862    :math:`2\pi`
:const:`pi_2`        1.5707963267948966    :math:`\pi/2`
:const:`pi_4`        0.78539816339744828   :math:`\pi/4`
:const:`one_pi`      0.31830988618379069   :math:`1/\pi`
:const:`two_pi`      0.63661977236758138   :math:`2/\pi`
:const:`sqrt2`       1.4142135623730951    :math:`\sqrt 2`
:const:`sqrt3`       1.7320508075688772    :math:`\sqrt 3`
:const:`sqrtpi`      1.7724538509055161    :math:`\sqrt{\pi}`
:const:`sqrt1_2`     0.70710678118654757   :math:`\sqrt{1/2}`
:const:`sqrt1_3`     0.57735026918962573   :math:`\sqrt{1/3}`
:const:`one_sqrtpi`  0.56418958354775628   :math:`1/\sqrt{\pi}`
:const:`two_sqrtpi`  1.1283791670955126    :math:`2/\sqrt{\pi}`
:const:`rad2deg`     57.295779513082323    :math:`180/\pi`
:const:`deg2rad`     0.017453292519943295  :math:`\pi/180`
===================  ====================  ====================

Physical Constants
==================

.. index::
   Physical constants
   CODATA

The following constants are the tolerances used by the physics of MAD-NG, e.g. a length below :const:`minlen` is considered as zero.

===============  ======  ====================================
MAD constants    Values  Description
===============  ======  ====================================
:const:`minlen`  1e-10   Minimum tolerance on lengths [m]
:const:`minang`  1e-15   Minimum tolerance on angles [rad]
:const:`minstr`  1e-15   Minimum tolerance on strengths [1/m]
===============  ======  ====================================

The following table lists some physical constants from the `CODATA 2018 <https://physics.nist.gov/cuu/pdf/wall_2018.pdf>`_ sheet.

.. tabularcolumns:: |l|l|J|

=================  ======================  ====================================================================
MAD constants      Values                  Description
=================  ======================  ====================================================================
:const:`clight`    299792458               Speed of light in vacuum :math:`c` [m/s]
:const:`mu0`       1.2566370621199999e-06  Permeability of vacuum :math:`\mu_0` [T.m/A]
:const:`epsilon0`  8.8541878128003851e-12  Permittivity of vacuum :math:`\epsilon_0` [F/m]
:const:`qelect`    1.602176634e-19         Elementary electric charge :math:`e` [C]
:const:`hbar`      6.582119569509066e-25   Reduced Planck's constant :math:`\hbar=h/(2\pi e)` [GeV.s], exact since SI 2019 (CODATA prints 6.582119569e-25, :math:`-7.7\times10^{-11}` relative)
:const:`amass`     0.93149410242           Unified atomic mass :math:`m_u\,c^2` [GeV]
:const:`umass`     0.93149410242           Unified atomic mass :math:`m_u\,c^2` [GeV] (alias of :const:`amass`)
:const:`emass`     0.00051099895           Electron mass :math:`m_e\,c^2` [GeV]
:const:`pmass`     0.93827208816           Proton mass :math:`m_p\,c^2` [GeV]
:const:`nmass`     0.93956542052           Neutron mass :math:`m_n\,c^2` [GeV]
:const:`mumass`    0.1056583755            Muon mass :math:`m_{\mu}\,c^2` [GeV]
:const:`deumass`   1.87561294257           Deuteron mass :math:`m_d\,c^2` [GeV]
:const:`eradius`   2.8179403262e-15        Classical electron radius :math:`r_e` [m]
:const:`alphaem`   0.0072973525693         Fine-structure constant :math:`\alpha`
=================  ======================  ====================================================================

The values agree with CODATA 2018 to the last digit, including :const:`mu0` (the measured value of the SI of 2019, no longer :math:`4\pi\cdot 10^{-7}`) and :const:`epsilon0` :math:`= 1/(\mu_0 c^2)` (to :math:`4\cdot 10^{-14}`). The current values of NIST (CODATA 2022) differ from these values by at most :math:`2\cdot 10^{-9}` relative: :math:`+1.3` to :math:`+1.5\cdot 10^{-9}` for the masses (the muon mass is unchanged), :math:`-2.0\cdot 10^{-9}` for :const:`eradius`, :math:`-6.8\cdot 10^{-10}` for :const:`alphaem` and :const:`mu0`, i.e. far below the accuracy of the lattices and of the beam energies. The classical radius :literal:`emrad` and the photon emission :literal:`aphot` of the :doc:`beam <mad_gen_beam>`, the kick of the :var:`wire` and the beam-beam derive from them.

.. ------------------------------------------------------------

Examples
========

The following example prints some mathematical and physical constants:

.. code-block:: mad

    local pi, eps, clight, qelect, emass, pmass, hbar in MAD.constant
    local printf in MAD.utility
    printf("%.10f %.3e\n", pi, eps)                       -- 3.1415926536 2.220e-16
    printf("%.0f %.9e\n", clight, qelect)                 -- 299792458 1.602176634e-19
    printf("%.9e %.9e\n", emass, pmass)                   -- 5.109989500e-04 9.382720882e-01 [GeV]
    printf("%.6e\n", hbar)                                -- 6.582120e-25 [GeV.s]

.. rubric:: Footnotes

.. [#f1] The constant :const:`nan` is provided for completeness, e.g. to compare with the results of external computations; it is never a valid value in MAD-NG.
