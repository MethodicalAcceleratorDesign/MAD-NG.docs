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

The :var:`beta0` *object* provides the following attributes, with the same names and meanings as the columns of the :doc:`twiss <mad_cmd_twiss>` *mtable*:

**x**, **px**, **y**, **py**, **t**, **pt**
	 The *numbers* specifying the orbit [m, 1, m, 1, m, 1]. They can also be given as the first six items of the list, i.e. :expr:`beta0 { x, px, y, py, t, pt }`. (default: :const:`0`).

**beta11**, **beta22**, **beta33**
	 The *numbers* specifying the optical functions :math:`\beta` of the modes 1, 2 and 3 in their planes [m]. (default: :const:`1`).

**alfa11**, **alfa22**, **alfa33**
	 The *numbers* specifying the optical functions :math:`\alpha` of the modes 1, 2 and 3 in their planes. (default: :const:`0`).

**gama11**, **gama22**, **gama33**
	 The *numbers* specifying the optical functions :math:`\gamma` of the modes 1, 2 and 3 in their planes [1/m], computed from :math:`\beta` and :math:`\alpha` if not given. (default: :const:`false`).

**betaij**, **alfaij**, **gamaij**
	 The *numbers* specifying the optical functions of the mode :math:`j` in the plane :math:`i \not= j` (Mais-Ripken), e.g. :literal:`beta12` (mode 2 in the plane :math:`x`), :literal:`alfa21`, :literal:`gama13`. (default: :const:`0` for :literal:`beta` and :literal:`alfa`, :const:`false` for :literal:`gama`).

**dx**, **dpx**, **dy**, **dpy**
	 The *numbers* specifying the dispersion functions [m, 1, m, 1]. (default: :const:`0`).

**ddx**, **ddpx**, **ddy**, **ddpy**
	 The *numbers* specifying the second order dispersions. (default: :const:`0`).

**wx**, **wxp**, **wy**, **wyp**
	 The *numbers* specifying the chromatic amplitude and phase functions. (default: :const:`0`).

**mu1**, **mu2**, **mu3**
	 The *numbers* specifying the phase advances of the modes [:math:`2\pi`]. (default: :const:`0`).

**dmu1**, **dmu2**, **dmu3**
	 The *numbers* specifying the chromatic derivatives of the phase advances [:math:`2\pi`]. (default: :const:`0`).

**betx**, **alfx**, **bety**, **alfy**, **r11**, **r12**, **r21**, **r22**, **kpa**
	 The *numbers* specifying the Edwards-Teng parametrization of the coupled optics, see the :ref:`twiss mtable <sec.twiss.mtable>`, with :literal:`ev1` and :literal:`ev2` required for a coupled block. (default: :const:`1` for :literal:`betx` and :literal:`bety`, :const:`false` for :literal:`kpa`, :const:`0` otherwise).

**rank**
	 A *number* specifying the rank of the normalizing map, i.e. :const:`4` or :const:`6`, deduced from the map if :const:`false`. (default: :const:`false`).

**cplg**
	 A *logical* specifying that the block holds the coupling optical functions. (default: :const:`false`).

**beta**
	 A *number* specifying the relativistic :math:`\beta` of the particle, stored with the block (e.g. by :literal:`frommap`). (default: :const:`1`).

**sdir**
	 A *number* specifying the :math:`s`-direction of the block, i.e. :const:`1` or :const:`-1`, stored with the block (e.g. by :literal:`frommap`). (default: :const:`1`).

**roll**
	 A *number* specifying the roll angle of the frame of :math:`A` [rad], i.e. the tilt of the element frame where the block is defined. (default: :const:`0`).

Methods
-------

The :var:`beta0` object provides the following methods:

**tomap**
	 A *method*	:literal:`(map, [save])` setting the *damap* :literal:`map` to the normalizing map :math:`A` of the block (orbit and linear part), and returning :literal:`map`. If :literal:`save` is :const:`true`, the rank deduced from the map is stored in the attribute :literal:`rank`.

**frommap**
	 A *method*	:literal:`(map, [cplg], [beta], [sdir])` setting the block from the normalizing *damap* :literal:`map` (inverse of :literal:`tomap`), with the attributes :literal:`cplg`, :literal:`beta` and :literal:`sdir` updated first, and returning the block. The phases restart from :const:`0` for a block not yet created from a damap.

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
