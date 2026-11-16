.. _ch.gen.madx:

MADX
====

Environment
-----------

The :literal:`MADX` object of the :literal:`MAD` environment is an object used as an environment that emulates the global workspace of MAD-X, see :ref:`Environments <ch.gen.obj>` of the object model. It holds:

- the constants of the :doc:`constant <mad_mod_const>` module and the elements of the :doc:`element <mad_gen_elements>` module;
- the MAD-X mathematical functions :literal:`abs`, :literal:`sqrt`, :literal:`exp`, :literal:`log`, :literal:`log10`, :literal:`sin`, :literal:`cos`, :literal:`tan`, :literal:`sinh`, :literal:`cosh`, :literal:`tanh`, :literal:`asin`, :literal:`acos`, :literal:`atan`, :literal:`asinh`, :literal:`acosh`, :literal:`atanh`, :literal:`floor`, :literal:`ceil`, :literal:`round`, :literal:`frac`, :literal:`fact`, :literal:`erf`, :literal:`erfc`, :literal:`sinc`;
- the MAD-X random functions :literal:`ranf()` (uniform in :math:`[0,1)`), :literal:`gauss()` (normal), :literal:`tgauss(cut)` (truncated normal), :literal:`poisson(lambda)` and :literal:`seed(n)`, drawn from a dedicated generator of the :doc:`random <mad_mod_randnum>` module, independent of the default generator of MAD-NG;
- the functions :literal:`cord2arc(l, angle)` and :literal:`arc2cord(l, angle)` converting the length of a bending magnet between chord and arc;
- the MAD-X elements that are not in MAD-NG, or differ from MAD-NG:

  - :literal:`multipole` with the attribute :literal:`angle` equal to :literal:`knl[1]` (MAD-X survey);
  - :literal:`rcollimator` and :literal:`ecollimator`, aliases of :literal:`collimator`;
  - :literal:`translation`, a :literal:`translate` with the MAD-X attribute :literal:`ds` mapped to :literal:`dz`;
  - :literal:`elseparator` with the MAD-X attributes :literal:`ex_l` and :literal:`ey_l` mapped to :literal:`exl` and :literal:`eyl`;
  - :literal:`beambeam` always :literal:`enabled` (as in MAD-X) and using the number of particles of the beam;
  - :literal:`hacdipole` and :literal:`vacdipole`, the AC dipoles with the MAD-X ramps :literal:`ramp1` to :literal:`ramp4` [turn] mapped to :literal:`ramp`;
  - :literal:`matrix`, a :literal:`genmap` built from the MAD-X attributes :literal:`kick1..6`, :literal:`rm11..rm66` (default identity) and :literal:`tm111..tm666`, i.e. :math:`x_i = k_i + R_{ij} x_j + T_{ijk} x_j x_k`;

- the table :literal:`MADX.option` with the fields :literal:`debug` (default :const:`false`), :literal:`info` (default :const:`false`), :literal:`warn` (default :const:`true`), :literal:`rbarc` (default :const:`false`, convert the lengths of the :literal:`rbend` from chord to arc) and :literal:`nopub` (default :const:`false`, do not publish the elements of the sequences in :literal:`MADX`);
- the methods :literal:`load`, :literal:`open_env` and :literal:`close_env` described below.

The undefined variables of :literal:`MADX` evaluate to :const:`0` as in MAD-X, with a warning useful to detect mistyped names. The sequences created inside the environment, i.e. between :literal:`MADX:open_env()` and :literal:`MADX:close_env()` or during :literal:`MADX:load`, publish their elements in :literal:`MADX` (unless :literal:`nopub`) and have a default :literal:`minlen` of :math:`10^{-6}` m.

Importing Sequences
-------------------

The method :literal:`MADX:load(src, [dst], [cfg])` translates the MAD-X file :literal:`src` into MAD-NG statements and runs them in the :literal:`MADX` environment, where the optional *table* :literal:`cfg` can contain the fields:

**reload**
	A *logical* forcing the translation even if the file :literal:`dst` is newer than :literal:`src`. (default: :const:`nil`).

**mad8**
	A *logical* specifying that :literal:`src` is a MAD8 file (statements ended by the end of lines, continuation by :literal:`&`). (default: :const:`nil`).

**rbarc**
	A *logical* converting the lengths of the :literal:`rbend` from chord to arc. (default: :literal:`MADX.option.rbarc`).

**nopub**
	A *logical* specifying to not publish the elements of the sequences in :literal:`MADX`. (default: :literal:`MADX.option.nopub`).

If the *string* :literal:`dst` is given, the translation is saved in this file (extension :literal:`.mad`), and later calls load directly :literal:`dst` without translation if it is newer than :literal:`src`, unless :literal:`reload=true`. A source file with the extension :literal:`.mad` is loaded without translation. The legacy form :literal:`MADX:load(src, dst, reload, mad8, rbarc, nopub)` is also accepted.


The positions :literal:`at` relative to :literal:`from` are measured from the centre of the :literal:`from` element whatever :literal:`refer`, as in MAD-X and MAD-NG. The MAD-X :literal:`octagon` aperture :literal:`{w, h, angle1, angle2}` is converted to the MAD-NG :literal:`octagon` :literal:`{w, h, l1, l2}` when :literal:`apertype` and :literal:`aperture` are in the same statement.

**Ions.** The MAD-X strengths are normalized by the rigidity :math:`P/q` of the particle, while MAD-NG strengths are normalized by :math:`P` for a unit charge and the kicks are multiplied by the charge. A MAD-X lattice of ions of charge :math:`Z`, mass :math:`M` and energy :math:`E` is tracked unchanged with the equivalent beam of charge :math:`1`, mass :math:`M/Z` and energy :math:`E/Z`, e.g. :expr:`beam:new_particle{particle='pb82eq', mass=M/82, charge=1}` and :expr:`beam{particle='pb82eq', energy=E/82}`, giving the same orbits and maps (magnetic, electric and RF fields), except for the synchrotron radiation and the quantities per particle (energy, momentum), which are per unit of charge.

Converting Scripts
------------------

Only the definitions of the MAD-X files are translated: the assignments of variables (:literal:`=` and deferred :literal:`:=`), the definitions and updates of elements (:literal:`name: class, attributes;` and :literal:`name, attributes;`), the sequences, the beam lines (:literal:`line=(...)`) and the attribute accesses :literal:`name->attr`. The type qualifiers :literal:`const`, :literal:`int`, :literal:`real` and :literal:`shared` are removed. The other MAD-X commands (e.g. :literal:`use`, :literal:`twiss`, :literal:`match`, :literal:`select`) are ignored with the warning :literal:`unsupported command, ignored`: the corresponding MAD-NG commands must be written in the MAD-NG script that uses the loaded definitions.

Converting Macros
-----------------

The MAD-X macros, the control statements :literal:`while` and :literal:`if`, and the commands with arguments are not supported by the translation. Their logic must be written in MAD-NG, e.g. with functions and loops of the scripting language.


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

