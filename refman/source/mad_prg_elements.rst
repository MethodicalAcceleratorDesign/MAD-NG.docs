.. _ch.prg.elems:

Elements
========

The elements are objects of the :doc:`object model <mad_gen_object>`, hence new elements are created by inheritance from the elements of the :doc:`element <mad_gen_elements>` module, and become classes as soon as they are used to create other elements.

Adding Elements
---------------

A new class of elements is created by calling an existing element with a name and a *table* of attributes, which defines or overrides the default values of the attributes for all its children. The physics of the element, i.e. its maps for :var:`survey` and :var:`track`, is inherited from its root element, e.g. a child of :var:`quadrupole` is tracked as a quadrupole. The following example defines the class of the main quadrupoles of length 1 m, the families :literal:`qf` and :literal:`qd` with their strengths deferred to the knobs of a table, and uses them in a sequence:

.. code-block:: mad

    local sequence, beam, twiss in MAD
    local quadrupole in MAD.element
    local k = { qf=0.3, qd=-0.3 }              -- knobs
    local mq = quadrupole 'mq' { l=1 }          -- class of main quadrupoles
    local qf = mq 'qf' { k1 := k.qf }           -- families (classes)
    local qd = mq 'qd' { k1 := k.qd }
    local seq = sequence 'fodo' { l=10, refer='entry', qf {at=0}, qd {at=5} }
    seq.beam = beam
    local t1 = twiss { sequence=seq }
    k.qf = 0.25                                 -- the elements follow the knob
    local t2 = twiss { sequence=seq }
    print(string.format("%.6f %.6f", t1.q1, t2.q1)) -- 0.245889 0.178646

The two tunes are those of the product of the thick quadrupole and drift matrices, :math:`\arccos(\mathrm{tr}\,M/2)/2\pi = 0.24588920` and :math:`0.17864626`.

The attributes are read through the inheritance chain at each use, so changing an attribute (or a knob of a deferred expression) of a class changes all its children that do not override it, see :ref:`Inheritance <ch.gen.obj>`. The method :literal:`:is_instanceOf(cls)` checks the class of an element.

Elements with new physics that cannot be expressed by the existing elements can be modeled with the generic elements:

- :var:`genmap`, a thin lens tracked with a user-defined :doc:`damap <mad_mod_diffmap>` applied once, possibly updated by the user function :literal:`update` before, with the thin multipoles :literal:`knl`, :literal:`ksl` as two half kicks around the map;
- :var:`linmap`, the linear map between two sets of optical functions;
- :var:`multipole` and the thin elements with the multipolar strengths :literal:`knl` and :literal:`ksl`,

see :doc:`Elements <mad_gen_elements>` for their attributes. The sub-elements (e.g. a thin multipole inside a thick element) are described in the same chapter.
