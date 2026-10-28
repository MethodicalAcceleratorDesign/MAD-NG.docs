.. _ch.gen.madx:

MADX
====

Environment
-----------

Importing Sequences
-------------------

The positions :literal:`at` relative to :literal:`from` are measured from the centre of the :literal:`from` element whatever :literal:`refer`, as in MAD-X and MAD-NG. The MAD-X :literal:`octagon` aperture :literal:`{w, h, angle1, angle2}` is converted to the MAD-NG :literal:`octagon` :literal:`{w, h, l1, l2}` when :literal:`apertype` and :literal:`aperture` are in the same statement.

**Ions.** The MAD-X strengths are normalized by the rigidity :math:`P/q` of the particle, while MAD-NG strengths are normalized by :math:`P` for a unit charge and the kicks are multiplied by the charge. A MAD-X lattice of ions of charge :math:`Z`, mass :math:`M` and energy :math:`E` is tracked unchanged with the equivalent beam of charge :math:`1`, mass :math:`M/Z` and energy :math:`E/Z`, e.g. :expr:`beam:new_particle{particle='pb82eq', mass=M/82, charge=1}` and :expr:`beam{particle='pb82eq', energy=E/82}`, giving the same orbits and maps (magnetic, electric and RF fields), except for the synchrotron radiation and the quantities per particle (energy, momentum), which are per unit of charge.

Converting Scripts
------------------

Converting Macros
-----------------


