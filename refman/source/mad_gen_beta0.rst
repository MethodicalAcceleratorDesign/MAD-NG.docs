Beta0 Blocks
============
.. _ch.gen.beta0:



The :var:`beta0` object is the *root object* of beta0 blocks that store information relative to the phase space at given positions, e.g. initial conditions, Poincaré section.

The :var:`beta0` module extends the :doc:`typeid <mad_mod_types>` module with the :func:`is_beta0` *function*, which returns :const:`true` if its argument is a :var:`beta0` object, :const:`false` otherwise.

Attributes
----------

The :var:`beta0` *object* provides the following attributes:

**particle**
	 A *string* specifying the name of the particle. (default: :literal:`"positron"`).


Methods
-------

The :var:`beta0` object provides the following methods:

**showdb**
	 A *method*	:literal:`([file])` displaying the content of the particles database to :literal:`file` (default: :literal:`io.stdout`).


Metamethods
-----------

The :var:`beta0` object provides the following metamethods:

**__init**
	 A *metamethod*	:literal:`()` returning :literal:`self` after having processed the attributes with the special protect-and-update mechanism, where the order of the updates is undefined. It also creates new particle on-the-fly if the :var:`mass` and the :var:`charge` are defined, and then select it.


The following attribute is stored with metamethods in the metatable, but has different purpose:

**__beta0**
	 A unique private *reference* that characterizes beta0 blocks.


-----

Initial conditions of the optical functions (beta block).

.. code-block:: lua

    local b0 = beta0 { beta11=b1, alfa11=a1, beta22=b2, alfa22=a2, dx=d, ... }
    local b0 = beta0 'name' { x, px, y, py, t, pt, ... } -- orbit as a list
    local map = b0:tomap(damap{})                        -- normalizing map A

The beta0 block stores an orbit and a set of optical functions defining the
normalizing map A used as initial conditions by track and twiss (X0=b0).

- Orbit: x, px, y, py, t, pt (default 0), or a list {x, px, y, py, t, pt}.
- Optical functions of the modes: alfaij, betaij, gamaij (i, j = 1..3,
  default beta11=beta22=beta33=1, gamaij optional), dispersions
  dx, dpx, dy, dpy, chromatic functions ddx, ddpx, ddy, ddpy, wx, wxp, wy,
  wyp, phases mu1, mu2, mu3, dmu1, dmu2, dmu3, Edwards-Teng parameters
  betx, alfx, bety, alfy, r11, r12, r21, r22, kpa.
- Flags: rank (4 or 6, default from the map), cplg (coupling), beta, sdir,
  roll (roll of the frame of A, i.e. tilt).
- The method tomap(map [, save]) sets the damap map to the normalizing map
  of the block (save=true stores the rank).
- The method frommap(map [, cplg, beta, sdir]) sets the block from the
  normalizing map (inverse of tomap), phases restart from 0 if new.

.. rubric:: Return values

The beta0 block.

.. rubric:: Examples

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


Examples
--------

.. rubric:: Footnotes

