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


MADX
----

Environment emulating the mad-x workspace.

.. code-block:: lua

    MADX:load(src [, dst] [, {reload=b, mad8=b, rbarc=b, nopub=b}])
    local lhcb1, kqf in MADX            -- access the loaded definitions
    MADX:open_env() ... MADX:close_env()  -- define in the MADX environment

The object MADX holds the definitions of MAD-X files translated to MAD-NG:
variables, deferred expressions (:=), elements, classes and sequences.

- load translates the MAD-X (or MAD8 with mad8=true) file src into the MAD
  file dst (if given, reused when newer than src unless reload=true) and
  runs it in MADX. Only definitions are translated: variables, elements,
  sequences and updates of elements or sequences (name, attr=val), the other
  MAD-X commands are ignored with a warning.
- MADX contains the constants and the elements of MAD, the MAD-X math
  functions (abs, sqrt, exp, log, sin, ..., ranf, gauss, tgauss, poisson,
  seed, floor, ceil, round, frac, fact, erf, erfc, sinc), cord2arc,
  arc2cord, and the MAD-X elements aliases rcollimator, ecollimator,
  translation, hacdipole, vacdipole, matrix, and multipole with angle=knl[1].
- MADX.option: debug, info, warn, rbarc (rbend lengths as arcs), nopub
  (do not publish the elements of the sequences in MADX).
- Undefined variables in MADX evaluate to 0 (MAD-X behavior).

.. rubric:: Return values

The MADX environment (object).

.. rubric:: Examples

.. code-block:: lua

    local MADX in MAD
    local f = assert(io.open('fodo.seq', 'w'))   -- small MAD-X sequence file
    f:write [[
    kqf := 0.3;
    qf: quadrupole, l=1, k1:=kqf;
    qd: quadrupole, l=1, k1:=-kqf;
    fodo: sequence, l=10, refer=entry;
    qf, at=0; qd, at=5;
    endsequence;
    ]]
    f:close()
    MADX:load('fodo.seq', 'fodo.mad')            -- translate to fodo.mad and load
    local fodo, qd in MADX
    MADX.kqf = 0.25                              -- deferred expressions follow
    print(fodo.l, #fodo, qd.k1)                  -- 10 4 -0.25
    os.remove('fodo.seq') os.remove('fodo.mad')

MADX environment
~~~~~~~~~~~~~~~~

Use of the madx object in scripts.

- local name in MADX extracts the definitions (variables, elements,
  sequences), MADX.var = val changes a variable and the deferred
  expressions (:=) of the elements follow, e.g. the strengths of matching
  knobs.
- MADX:open_env() makes the variables of MADX accessible as globals in the
  following statements up to MADX:close_env(), e.g. to write MAD-X like
  expressions: kqf = 0.3 ; qf = quadrupole { k1 := kqf }.
- Undefined variables in MADX evaluate to 0 as in MAD-X, with a warning
  (useful to detect mistyped names).
- option.madxenv holds MADX between open_env and close_env (also during
  load): the sequences built then publish their elements in MADX.

MADX names
~~~~~~~~~~

Names of the mad-x definitions in mad-ng.

MAD-X names are not case sensitive and can contain '.' and '$', they are
converted when loaded:

- the variables (and the classes of elements) of MADX are in lower case
  with '.' and '$' replaced by '_', e.g. k.qf -> MADX.k_qf, mq.1 ->
  MADX.mq_1 (the element object);
- the names of the elements and of the sequences (attribute name, mtable
  rows) are in upper case and keep their characters, e.g. the element
  MADX.mq_1 has the name 'MQ.1', accessible in its sequence by seq['MQ.1']
  and in the mtables of the commands by tbl['MQ.1'];
- the type modifiers int, real, const and shared are removed, the
  expressions using -> (e.g. lhcb1->l) become attribute accesses.

