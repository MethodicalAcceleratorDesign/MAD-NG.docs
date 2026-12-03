Beta0 Blocks
============
.. _ch.gen.beta0:

The :var:`beta0` object is the *root object* of beta0 blocks that store information relative to the phase space at given positions, i.e. an orbit and a set of optical functions defining a normalizing map :math:`A`, e.g. initial conditions of :var:`track` and :var:`twiss` (:expr:`X0=b0`), or a Poincaré section.

The :var:`beta0` module extends the :doc:`typeid <mad_mod_types>` module with the :func:`is_beta0` *function*, which returns :const:`true` if its argument is a :var:`beta0` object, :const:`false` otherwise.

.. code-block:: lua

    local b0 = beta0 { beta11=b1, alfa11=a1, beta22=b2, alfa22=a2, dx=d, ... }
    local b0 = beta0 'name' { x, px, y, py, t, pt, ... } -- orbit as a list
    local map = b0:tomap(damap{})                        -- normalizing map A

Attributes
----------

The :var:`beta0` *object* provides the following attributes, with the same names and meanings as the columns of the :doc:`twiss <mad_cmd_twiss>` *mtable*. The method :literal:`tomap` uses the orbit, the optical functions of the modes in their planes, the dispersions and, for a coupled block, :literal:`beta12`, :literal:`beta21`, :literal:`alfa12`, :literal:`alfa21`, :literal:`kpa`, :literal:`ev1` and :literal:`ev2`; the other attributes are set by :literal:`frommap` or by :var:`twiss` and are not used to build the normalizing map:

**x**, **px**, **y**, **py**, **t**, **pt**
	 The *numbers* specifying the orbit [m, 1, m, 1, m, 1]. They can also be given as the first six items of the list, i.e. :expr:`beta0 { x, px, y, py, t, pt }`. (default: :const:`0`).

**beta11**, **beta22**, **beta33**
	 The *numbers* specifying the optical functions :math:`\beta` of the modes 1, 2 and 3 in their planes [m], which must be positive. (default: :const:`1`).

**alfa11**, **alfa22**, **alfa33**
	 The *numbers* specifying the optical functions :math:`\alpha` of the modes 1, 2 and 3 in their planes. (default: :const:`0`).

**gama11**, **gama22**, **gama33**
	 The *numbers* specifying the optical functions :math:`\gamma` of the modes 1, 2 and 3 in their planes [1/m], computed from :math:`\beta` and :math:`\alpha` if not given. (default: :const:`false`).

**betaij**, **alfaij**, **gamaij**
	 The *numbers* specifying the optical functions of the mode :math:`j` in the plane :math:`i \not= j` (Mais-Ripken), e.g. :literal:`beta12` (mode 2 in the plane :math:`x`), :literal:`alfa21`, :literal:`gama13`. A non-zero :literal:`beta12` or :literal:`beta21` makes the block coupled for :literal:`tomap`, which uses only the :math:`x`-:math:`y` terms; :literal:`frommap` sets them all if :literal:`cplg` is :const:`true` (the terms of the mode 3 in 6D only). (default: :const:`0` for :literal:`beta` and :literal:`alfa`, :const:`false` for :literal:`gama`).

**dx**, **dpx**, **dy**, **dpy**
	 The *numbers* specifying the dispersion functions [m, 1, m, 1]. (default: :const:`0`).

**ddx**, **ddpx**, **ddy**, **ddpy**
	 The *numbers* specifying the second order dispersions, set by :var:`twiss` with the chromatic functions. (default: :const:`0`).

**wx**, **wxp**, **wy**, **wyp**
	 The *numbers* specifying the chromatic amplitude and phase functions, set by :var:`twiss` with the chromatic functions. (default: :const:`0`).

**mu1**, **mu2**, **mu3**
	 The *numbers* specifying the phase advances of the modes [:math:`2\pi`], cumulated by :literal:`frommap` from :const:`0` for a block not yet set from a damap. (default: :const:`0`).

**dmu1**, **dmu2**, **dmu3**
	 The *numbers* specifying the chromatic derivatives of the phase advances [:math:`2\pi`], set by :var:`twiss` with the chromatic functions. (default: :const:`0`).

**betx**, **alfx**, **bety**, **alfy**, **r11**, **r12**, **r21**, **r22**, **kpa**, **ev1**, **ev2**
	 The Edwards-Teng parametrization of the coupled optics (Lebedev-Bogacz), see the :ref:`twiss mtable <sec.twiss.mtable>`, set by :literal:`frommap` if :literal:`cplg` is :const:`true`: the *numbers* :literal:`betx` to :literal:`r22`, the coupling parameter :literal:`kpa`, and the *complex* :literal:`ev1` and :literal:`ev2` of the phases of the coupled modes. For a coupled block, :literal:`tomap` requires :literal:`ev1`, :literal:`ev2`, and :literal:`kpa` or :literal:`gama11` (:literal:`kpa` is then computed from :literal:`beta11`, :literal:`alfa11` and :literal:`gama11`), an error being raised otherwise. (default: :const:`1` for :literal:`betx` and :literal:`bety`, :const:`false` for :literal:`kpa`, none for :literal:`ev1` and :literal:`ev2`, :const:`0` otherwise).

**rank**
	 A *number* specifying the rank of the normalizing map, i.e. :const:`4` or :const:`6`, deduced from the map if :const:`false`. (default: :const:`false`).

**cplg**
	 A *logical* specifying that the block holds the coupling optical functions. (default: :const:`false`).

**beta**
	 A *number* specifying the relativistic :math:`\beta` of the particle, stored with the block (e.g. by :literal:`frommap`). (default: :const:`1`).

**sdir**
	 A *number* specifying the :math:`s`-direction of the block, i.e. :const:`1` or :const:`-1`, stored with the block (e.g. by :literal:`frommap`). (default: :const:`1`).

**roll**
	 A *number* specifying the roll angle of the frame of :math:`A` [rad], i.e. the tilt of the element frame where the block is defined: :literal:`frommap` rotates the orbit and :math:`A` back to the laboratory frame. (default: :const:`0`).

Methods
-------

The :var:`beta0` object provides the following methods:

**tomap**
	 A *method*	:literal:`(map, [save])` setting the *damap* :literal:`map` to the normalizing map :math:`A` of the block, i.e. the identity around the orbit (higher orders cleared) with the linear part :math:`A`, setting its :literal:`status` to :literal:`"Aset"`, and returning :literal:`map`. The rank is :literal:`rank`, or :const:`6` if the row of :literal:`pt` in :math:`A` is not the identity within :const:`1e-12` (e.g. :literal:`beta33` or :literal:`alfa33` not :const:`1` or :const:`0`) and :const:`4` otherwise, stored in :literal:`rank` if :literal:`save` is :const:`true`. The vector of the orbit and the matrix :math:`A` are stored in the fields :literal:`X` and :literal:`A` of the block, and a warning is emitted if :math:`A` is not symplectic.

**frommap**
	 A *method*	:literal:`(map, [cplg], [beta], [sdir])` setting the block from the orbit and the linear part of the normalizing *damap* :literal:`map` (inverse of :literal:`tomap`, with the damping of the modes removed), with the attributes :literal:`cplg`, :literal:`beta` and :literal:`sdir` updated first when given, and returning the block. It sets the orbit, the optical functions of the modes in their planes (:literal:`beta33=1`, :literal:`alfa33=0`, :literal:`gama33=1` in 4D), the dispersions, the rank and the phases, which start from :const:`0` for a block not yet set from a damap and are cumulated otherwise, and, if :literal:`cplg` is :const:`true`, the coupling terms and the Edwards-Teng parametrization.

**fromrow**
	 A *method*	:literal:`(tbl, [key], [ref])` setting the block from the row :literal:`key` (index or name, default :const:`1`, :literal:`ref` as for :literal:`mtable:getrow`) of the :var:`twiss` *mtable* :literal:`tbl`, with all the attributes of the block present as columns, plus :literal:`ev1` and :literal:`ev2`, and returning the block. It restarts the optics at any row, also coupled, e.g. :expr:`twiss { sequence=seq, range={name, '#e'}, coupling=true, X0=beta0{}:fromrow(tw, name) }`. The phases :literal:`mu1`, :literal:`mu2`, :literal:`mu3` restart from :const:`0`. An error is raised if :literal:`tbl` is not a :var:`twiss` *mtable*, if it was converted by :literal:`dpder`, or if the row is not valid.

Examples
--------

The following example computes the periodic optics of a FODO cell, then uses its initial optical functions as the beta0 block of a transfer line, giving the same final optics:

.. code-block:: lua

    local sequence, beam, twiss, beta0 in MAD
    local quadrupole in MAD.element
    local printf in MAD.utility
    local seq = sequence 'fodo' { l=10, refer='entry',
      quadrupole 'qf' { at=0, l=1, k1= 0.3 },
      quadrupole 'qd' { at=5, l=1, k1=-0.3 },
    }
    seq.beam = beam { particle='proton', energy=450 }
    local tws = twiss { sequence=seq }                     -- periodic
    local b0  = beta0 { beta11=tws.beta11[1], alfa11=tws.alfa11[1],
                        beta22=tws.beta22[1], alfa22=tws.alfa22[1] }
    local tw0 = twiss { sequence=seq, X0=b0 }              -- transfer line
    printf("%.6f %.6f\n", tw0.beta11[#tw0], tws.beta11[#tws])
                                                      -- 15.383765 15.383765

Verified properties
-------------------

A :var:`beta0` block from a row of the periodic :var:`twiss` of a ring, used as :literal:`X0` of :var:`twiss` on the ring as a line, gives back the periodic optics. The ring has 8 FODO cells of 10 m (quadrupoles of 1 m with :math:`k_1=\pm 0.3` at 0 and 5 m, sector bends of 2 m and :math:`\pi/8` at 1.5 and 6.5 m, a marker :literal:`mk` at 4.5 m, protons of 20 GeV), coupled by a thin skew quadrupole :literal:`ksl={0, 0.02}` per cell at 4 m. The largest difference of the optical functions :literal:`beta11` to :literal:`alfa21` and of the dispersions, relative to the function (absolute below 1), is:

.. list-table::
   :header-rows: 1
   :widths: 50 25 25

   * - Block
     - Range
     - Largest difference
   * - :func:`fromrow` of the first row, :literal:`coupling=true`
     - ring
     - 8e-15
   * - :func:`fromrow` of the row :literal:`'mk[3]'`, :literal:`coupling=true`
     - :literal:`'mk[3]'` to the end
     - 3e-15
   * - by hand: orbit, :literal:`beta11` to :literal:`alfa21`, dispersions, :literal:`kpa`, :literal:`ev1`, :literal:`ev2`
     - ring
     - 8e-15
   * - by hand: orbit, :literal:`beta11`, :literal:`alfa11`, :literal:`beta22`, :literal:`alfa22`, dispersions (without skew quadrupole)
     - ring
     - 1e-15

A coupled block, with :literal:`beta12` or :literal:`beta21` non zero, needs :literal:`ev1`, :literal:`ev2` and :literal:`kpa` (or :literal:`gama11`). Without :literal:`kpa` and :literal:`gama11`, the error :literal:`invalid coupled beta0 block (kpa or gama11 expected)` is raised, as the uncoupled relation for :literal:`gama11` would give a wrong optics.
