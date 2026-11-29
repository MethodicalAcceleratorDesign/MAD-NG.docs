.. _ch.gen.madx:

MADX
====

The :literal:`MADX` object of the :literal:`MAD` environment emulates the global workspace of MAD-X. It is an *object* used as an environment (see :ref:`Environments <ch.gen.obj>` of the object model) that holds the definitions of the MAD-X files translated to MAD-NG: variables, deferred expressions, elements, classes of elements and sequences. Its main purpose is to load the existing MAD-X lattices, their settings and their "business logic", and to make them available to the MAD-NG scripts.

Environment
-----------

The :literal:`MADX` environment contains:

- the constants of the :doc:`constant <mad_mod_const>` module with their MAD values, never those of MAD-X (e.g. :literal:`emass`, :literal:`mumass` and :literal:`hbar`), and the elements of the :doc:`element <mad_gen_elements>` module;
- the MAD-X names of constants :literal:`degrad` and :literal:`raddeg` (the MAD constants :literal:`rad2deg` and :literal:`deg2rad`), :literal:`erad` (:literal:`eradius`) and :literal:`prad` (:math:`\text{erad}\,\text{emass}/\text{pmass}`);
- the MAD-X mathematical functions :literal:`abs`, :literal:`sqrt`, :literal:`exp`, :literal:`log`, :literal:`log10`, :literal:`sin`, :literal:`cos`, :literal:`tan`, :literal:`sinh`, :literal:`cosh`, :literal:`tanh`, :literal:`asin`, :literal:`acos`, :literal:`atan`, :literal:`asinh`, :literal:`acosh`, :literal:`atanh`, :literal:`floor`, :literal:`ceil`, :literal:`round`, :literal:`frac`, :literal:`fact`, :literal:`erf`, :literal:`erfc` and :literal:`sinc`;
- the MAD-X random functions :literal:`ranf()` (uniform in :math:`[0,1)`), :literal:`gauss()` (normal), :literal:`tgauss(cut)` (truncated normal), :literal:`poisson(lambda)` and :literal:`seed(n)`, drawn from a dedicated MAD-X generator of the :doc:`random <mad_mod_randnum>` module, independent of the default generator of MAD-NG;
- the functions :literal:`cord2arc(l, angle)` and :literal:`arc2cord(l, angle)` converting the length of a bending magnet between chord and arc;
- the MAD-X elements that are not in MAD-NG, or differ from MAD-NG:

  - :literal:`multipole` with the attribute :literal:`angle` equal to :literal:`knl[1]`, as in the survey of MAD-X: :literal:`knl[1]` bends the reference orbit in the survey and in the tracking (up to a residual angle of order :math:`\text{knl}[1]^3/24` in the tracking, see :var:`multipole`), while :literal:`ksl[1]` is a vertical kick of the reference particle on the straight reference orbit of the survey, as for the :var:`multipole` of MAD-NG. The tracking of MAD-X removes :literal:`ksl[1]` from the reference particle (only its momentum dependent part remains): the orbits differ for the MAD-X multipoles with :literal:`ksl[1]` not zero;
  - :literal:`rcollimator` and :literal:`ecollimator`, aliases of :literal:`collimator`;
  - :literal:`rfmultipole` with :expr:`knorm=true`, i.e. :literal:`knl` and :literal:`ksl` normalized as in MAD-X, and the phases :literal:`pnl` and :literal:`psl` per order (default :const:`0`), equal to the :literal:`track` of MAD-X 5.09.01 to the 10 printed digits;
  - :literal:`translation`, a :literal:`translate` with the MAD-X attribute :literal:`ds` mapped to :literal:`dz`;
  - :literal:`elseparator` with the MAD-X attributes :literal:`ex_l` and :literal:`ey_l` mapped to :literal:`exl` and :literal:`eyl`;
  - :literal:`beambeam` always :literal:`enabled`, as in MAD-X, and using the number of particles of the beam;
  - :literal:`hacdipole` and :literal:`vacdipole`, the AC dipoles with the MAD-X ramps :literal:`ramp1` to :literal:`ramp4` [turn] mapped to :literal:`ramp`;
  - :literal:`matrix`, a :literal:`genmap` built from the MAD-X attributes :literal:`kick1..6`, :literal:`rm11..rm66` (default identity) and :literal:`tm111..tm666`, i.e. :math:`x_i = k_i + R_{ij} x_j + T_{ijk} x_j x_k`;

- the MAD-X keywords used as values, e.g. :literal:`apertype=circle` or :literal:`refer=entry`, which hold their name as a *string*: :literal:`centre`, :literal:`circle`, :literal:`ellipse`, :literal:`rectangle`, :literal:`rectcircle`, :literal:`rectellipse`, :literal:`racetrack`, :literal:`octagon`, :literal:`entry` and :literal:`exit`, with :literal:`center` equal to :literal:`'centre'` and :literal:`lhcscreen` to :literal:`'rectcircle'`;
- the *table* :literal:`MADX.option` with the fields :literal:`debug` (default: :const:`false`), :literal:`info` (default: :const:`false`), :literal:`warn` (default: :const:`true`), :literal:`rbarc` (default: :const:`false`), which converts the lengths of the :literal:`rbend` from chord to arc, and :literal:`nopub` (default: :const:`false`), which disables the publication of the elements of the sequences in :literal:`MADX`;
- the methods :literal:`load`, :literal:`open_env` and :literal:`close_env` described below.

The undefined variables of :literal:`MADX` evaluate to :const:`0` as in MAD-X, with a warning useful to detect mistyped names (if :literal:`MADX.option.warn` is :const:`true`), and are then defined to :const:`0`, i.e. the warning is emitted once per name. The sequences created inside the environment, i.e. between :literal:`MADX:open_env()` and :literal:`MADX:close_env()` or during :literal:`MADX:load`, publish their elements in :literal:`MADX` (unless :literal:`nopub`) and have a default :literal:`minlen` of :math:`10^{-6}` m. The option :literal:`MAD.option.madxenv` holds :literal:`MADX` between :literal:`MADX:open_env()` and :literal:`MADX:close_env()`, while the sequences translated by :literal:`MADX:load` are attached to :literal:`MADX` by their translation.

Names
-----

The MAD-X names are not case sensitive and can contain the characters :literal:`.` and :literal:`$`, which are not valid in MAD-NG identifiers. They are converted when the definitions are loaded:

- the variables and the classes of elements of :literal:`MADX` are in lower case with :literal:`.` and :literal:`$` replaced by :literal:`_`, e.g. :literal:`k.qf` becomes :literal:`MADX.k_qf` and the element :literal:`mq.1` becomes :literal:`MADX.mq_1`;
- the names of the elements and of the sequences, i.e. their attribute :literal:`name` and the rows of the mtables, are in upper case and keep their characters, e.g. the element :literal:`MADX.mq_1` has the name :literal:`'MQ.1'`, accessible in its sequence by :expr:`seq['MQ.1']` and in the mtables of the commands by :expr:`tbl['MQ.1']`;
- the names that are Lua keywords (:literal:`and`, :literal:`break`, :literal:`do`, :literal:`else`, :literal:`elseif`, :literal:`end`, :literal:`for`, :literal:`function`, :literal:`goto`, :literal:`in`, :literal:`local`, :literal:`nil`, :literal:`not`, :literal:`or`, :literal:`repeat`, :literal:`then`, :literal:`until`) get a trailing :literal:`_`, e.g. :literal:`end` becomes :literal:`MADX.end_` (:expr:`MADX['end']` and :literal:`MADX.END` also work), while :literal:`true` and :literal:`false` stay the logicals of MAD-X;
- the type qualifiers :literal:`const`, :literal:`int`, :literal:`real` and :literal:`shared` are removed, the attribute accesses :literal:`name->attr` (e.g. :literal:`lhcb1->l`) become attribute accesses :literal:`name.attr`.
- the power operator uses native MAD-NG associativity, so :literal:`2^3^2` means :literal:`2^(3^2)` and evaluates to :const:`512`. Use explicit parentheses to preserve a grouping from MAD-X.

Importing Sequences
-------------------

The method :literal:`MADX:load(src, [dst], [cfg])` translates the MAD-X file :literal:`src` into MAD-NG statements and runs them in the :literal:`MADX` environment, where the optional *table* :literal:`cfg` can contain the fields:

**reload**
	A *logical* forcing the translation even if the file :literal:`dst` is newer than :literal:`src`. (default: :const:`nil`).

**mad8**
	A *logical* specifying that :literal:`src` is a MAD8 file, i.e. with statements ended by the end of lines and continued by :literal:`&`. (default: :const:`nil`).

**rbarc**
	A *logical* converting the lengths of the :literal:`rbend` from chord to arc. MAD-X has :literal:`RBARC=true` by default, i.e. the length of its :literal:`RBEND` is the chord, converted to the arc internally, while the default of MAD-NG is :const:`false`, i.e. the length is taken as the arc. Hence a MAD-X lattice of :literal:`RBEND` needs :literal:`rbarc=true` to reproduce MAD-X, e.g. an :literal:`RBEND` of 2 m and angle 0.2 gets the arc 2.003337 m with :literal:`rbarc=true` and 2 m without (0.17% shorter). The conversion applies to the elements of the :literal:`SEQUENCE` of MAD-X, not to the :literal:`RBEND` of a :literal:`LINE`, which keeps its length. (default: :literal:`MADX.option.rbarc`).

**nopub**
	A *logical* specifying to not publish the elements of the sequences in :literal:`MADX`. (default: :literal:`MADX.option.nopub`).

**chunksz**
	A *number* specifying the number of translated lines compiled together, i.e. the size of the chunks that keep each compilation within the limits of the compiler on large files. (default: :const:`4000`).

If the *string* :literal:`dst` is given, the translation is saved in this file (extension :literal:`.mad`), and the later calls load directly :literal:`dst` without translation if it is newer than :literal:`src`, unless :literal:`reload=true`. A source file with the extension :literal:`.mad` is loaded without translation. The legacy form :literal:`MADX:load(src, dst, reload, mad8, rbarc, nopub)` is also accepted.

The positions :literal:`at` relative to :literal:`from` are measured from the centre of the :literal:`from` element whatever :literal:`refer`, as in MAD-X. The MAD-X :literal:`octagon` aperture :literal:`{w, h, angle1, angle2}` is converted to the MAD-NG :literal:`octagon` :literal:`{w, h, l1, l2}` when :literal:`apertype` and :literal:`aperture` are in the same statement.

Once loaded, the definitions are retrieved with the :literal:`local ... in` syntax, e.g. :expr:`local lhcb1, kqf in MADX`, and changing a variable, e.g. :expr:`MADX.kqf = 0.25`, updates the deferred expressions (:literal:`:=`) of the elements that depend on it, e.g. the strengths of the matching knobs. The methods :literal:`MADX:open_env()` and :literal:`MADX:close_env()` make the variables of :literal:`MADX` accessible as global variables in the statements between them, e.g. to write MAD-X like definitions:

.. code-block:: mad

    MADX:open_env()
    mq_k1 = 0.01                     -- mq.k1 is not a valid identifier!
    MQ = QUADRUPOLE {l=1, k1:=MQ_K1} -- MADX environment is case insensitive
    MADX:close_env()                 -- but not the attributes of objects!
    local mq in MADX
    print(mq.k1)                     -- display: 0.01
    MADX.MQ_K1 = 0.02
    print(mq.k1)                     -- display: 0.02

Converting Scripts
------------------

Only the definitions of the MAD-X files are translated: the assignments of variables (:literal:`=` and deferred :literal:`:=`), the definitions and updates of elements (:literal:`name: class, attributes;` and :literal:`name, attributes;`), the sequences, the beam lines (:literal:`line=(...)`) and the attribute accesses :literal:`name->attr`. The other MAD-X commands (e.g. :literal:`use`, :literal:`twiss`, :literal:`match`, :literal:`select`) are ignored with the warning :literal:`unsupported command, ignored`: the corresponding MAD-NG commands must be written in the MAD-NG script that uses the loaded definitions.

Converting Macros
-----------------

The MAD-X macros, the control statements :literal:`while` and :literal:`if`, and the commands with arguments are not supported by the translation: a block :literal:`if`, :literal:`elseif`, :literal:`else`, :literal:`while` or :literal:`macro` is ignored up to its closing brace with a warning, none of its statements being executed. Their logic must be written in MAD-NG, e.g. with functions and loops of the scripting language.

Ions
----

The MAD-X strengths are normalized by the rigidity :math:`P/q` of the particle, while the MAD-NG strengths are normalized by :math:`P` for a unit charge and the kicks are multiplied by the charge. A MAD-X lattice of ions of charge :math:`Z`, mass :math:`M` and energy :math:`E` is tracked unchanged with a beam created with :expr:`option.nocharge=true`, e.g. :expr:`beam{particle='pb208', energy=E/82}` for the particle :literal:`pb208` of mass :math:`M` and charge :const:`82`, which gives the equivalent particle of charge :const:`1`, mass :math:`M/82` and :literal:`nchg=82`: the same orbits and maps (magnetic, electric and RF fields), the synchrotron radiation of the ion, and the energy and the momentum per unit charge, see :doc:`beam <mad_gen_beam>`. The other differences of physics with MAD-X and MADX-PTC are listed in :doc:`Differences with MAD-X and PTC <mad_phy_differences>`.

Verified properties
-------------------

The translation was checked on a small MAD-X file loaded with :literal:`rbarc=true`:

- a :literal:`matrix` of length 2 m with :literal:`kick1=1e-4`, :literal:`rm12=2`, :literal:`rm21=-0.1`, :literal:`tm111=3` and :literal:`tm216=0.5` is a :literal:`genmap` (thin lens of length 2 m) that maps the particle :math:`(x, p_x, p_t) = (10^{-3}, 2\cdot 10^{-4}, 10^{-3})` to :math:`x = k_1 + x + R_{12}p_x + T_{111}x^2` and :math:`p_x = R_{21}x + p_x + T_{216}x\,p_t` exactly;
- an :literal:`rbend` of 2 m and angle 0.2 gets the arc :math:`2\cdot 0.1/\sin 0.1 = 2.003337226327` m;
- the :literal:`octagon` :literal:`{0.04, 0.03, 0.4, 1.2}` becomes :literal:`{0.04, 0.03, 0.028336612918954, 0.013088271250474}`, i.e. :math:`l_1 = w - h/\tan a_2` and :math:`l_2 = h - w\tan a_1`, see :doc:`aperture <mad_phy_aperture>`.

Examples
--------

The following example writes a small MAD-X sequence file, translates and loads it, and shows that the deferred expressions follow the changes of the variables:

.. code-block:: mad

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
