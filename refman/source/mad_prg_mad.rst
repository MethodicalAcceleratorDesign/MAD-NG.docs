.. _ch.prg.madenv:

MAD environment
===============

The :literal:`MAD` environment provides a direct 1-level access to all the embedded modules of the MAD application, e.g. the commands, the objects, the types and the modules described in this manual. It is automatically loaded in the global environment :literal:`_G` when the application starts, unless the command line option :literal:`-M` is used. The scripts run in strict mode, i.e. reading or writing an undeclared global variable emits a warning, see :literal:`strict` in :doc:`External modules <mad_mod_extern>`.

All the components of :literal:`MAD` can be accessed using the table access, or retrieved in local variables (recommended) with the :literal:`local ... in` syntax extension:

.. code-block:: lua

    local sequence, twiss in MAD                -- local in table syntax
    local quad = MAD.element.quadrupole         -- local assignment
    local mad = MAD                             -- keep a local reference
    local drift in mad.element                  -- retrieve from the local
    print(sequence == mad.sequence, quad.kind, drift.kind)
                                                -- true quadrupole drift

Writing a new variable in :literal:`MAD` raises an error, the function :literal:`import` must be used instead to extend the environment.

Command line
------------

The command line of the application is :literal:`mad [options]... [script [args]...]`, where the arguments of the script are stored in the global *table* :literal:`arg` (:literal:`arg[0]` is the script name). The option :literal:`-h` lists the options of LuaJIT (see :doc:`Introduction <mad_gen_intro>`), and MAD adds the following options:

**-M**
	Do not load the :literal:`MAD` environment.

**-Mt[=n]**
	Set the trace level :literal:`option.debug` to :literal:`n` (default: :const:`1`).

**-MT[=n]**
	Idem :literal:`-Mt`, and also set :literal:`option.location` to print the location of the traces.

Functions and tables
--------------------

The :literal:`MAD` environment provides the following functions and tables:

**import**
	A *function* :literal:`(mod, [override])` importing modules, tables, functions, objects, etc. into the :literal:`MAD` environment. If :literal:`mod` is a *string*, it is the name of a module loaded by :literal:`require` before further processing (the module :literal:`madl_mod` or :literal:`mod`). If :literal:`mod` or the value returned by :literal:`require` is a raw *table*, each pair (*key*, *value*) of this table with a *string* key not starting with :literal:`__` is added individually to the :literal:`MAD` environment. An error is raised if a key already exists with another value, unless :literal:`override` is :const:`true` (default: :const:`false`), and nothing is imported in this case. A module given by name is imported once, i.e. importing it again does nothing, and the help of a module :literal:`madl_mod` is loaded from :literal:`madh_mod`. It returns the :literal:`MAD` environment.

**export**
	A *function* :literal:`([key], [ctx], [override])` exporting the components of the :literal:`MAD` environment selected by the *string* :literal:`key` or the *list* of keys (all the components if omitted) to the context :literal:`ctx` (default: :literal:`_G`). An error is raised if a key already exists in :literal:`ctx`, unless :literal:`override` is :const:`true` (default: :const:`false`), and a *logical* given in place of :literal:`ctx` is the :literal:`override` for :literal:`_G`, e.g. :expr:`MAD.export('tostring', true)` replaces the function :literal:`tostring` of Lua. The components exported to :literal:`_G` are declared as global variables, i.e. their reads and writes give no warning in strict mode (see :doc:`strict <mad_mod_extern>`). It returns the :literal:`MAD` environment.

**help**
	A *function* :literal:`([topic], [file])` displaying the online help, see :doc:`Introduction <mad_gen_intro>`: :literal:`help()` lists the topics, :literal:`help 'topic'` displays a page and its subtopics, :literal:`help 'topic subtopic'` a subtopic, a name that is not a topic is searched as a pattern, and :literal:`help('**', file)` writes the whole help into :literal:`file`.

**show**
	A *function* :literal:`(a, [cls|levels])` displaying the type and the address of :literal:`a`, then one line per variable (key, type and value) sorted by key, then the items of its *list* part. For objects, only their own variables are shown, unless :literal:`cls` is given (variables inherited up to the class :literal:`cls`) or a number of parent levels (negative for all the levels up to :literal:`object`).

**warn**
	A *function* :literal:`(fmt, ...)` printing :literal:`"warning: "` followed by :literal:`string.format(fmt, ...)` on the error output. The warnings are always printed.

**trace**
	A *function* :literal:`(level, fmt, ...)` printing the formatted message only if :literal:`level <= option.debug`, with its location in the source code if :literal:`option.location` is set. The commands of MAD use the levels :const:`1` to :const:`3` for increasing details.

**checkglobal**
	A *function* :literal:`([extra])` printing the variables of the global environment :literal:`_G` and of :literal:`MAD` that are not expected (e.g. a missing :literal:`local`), except the names in the *table* :literal:`extra`. It is called once after loading MAD.

**cvname**
	A read-only *table* of the default names of the canonical variables of the damaps and of the tracked particles for :literal:`n` variables, i.e. :literal:`cvname[n]` is a *list* of names and a map of the names to their index: :literal:`{'x'}`, :literal:`{'x','px'}`, :literal:`{'x','px','pt'}`, :literal:`{'x','px','y','py'}`, :literal:`{'x','px','y','py','pt'}` and :literal:`{'x','px','y','py','t','pt'}` for :literal:`n=1..6`, e.g. :expr:`cvname[6].pt == 6`.

**env**
	A read-only *table* of information about the application: :literal:`version` and :literal:`version_date` (e.g. :literal:`"1.2.0"` and :literal:`"2026.11.24"`), :literal:`os` and :literal:`arch` (operating system and 32 or 64 bits), :literal:`progname` and :literal:`progpath` (name and path of the executable), :literal:`currpath` and :literal:`homepath` (current and home directories), :literal:`dirsep` (directory separator :literal:`'/'` or :literal:`'\\'`), :literal:`arg` (the command line arguments), and the functions :literal:`is_tty()` and :literal:`is_interactive()` returning :const:`true` if the standard input is a terminal and if MAD runs in interactive mode.

**option**
	A *table* of the global options of MAD described below.

Options
-------

The *table* :literal:`MAD.option` holds the global options of MAD, reading or writing an unknown option raises an error. The physics options change the behavior of all the commands that use them:

**strfmt**
	A *string* specifying the format of the strings, e.g. in :literal:`num2str`, :literal:`mtable` and :literal:`print`. (default: :literal:`"% -25s"`).

**intfmt**
	A *string* specifying the format of the integers, e.g. in :literal:`int2str`, :literal:`imatrix` and :literal:`mtable`. (default: :literal:`"% -10d"`).

**numfmt**
	A *string* specifying the format of the numbers, e.g. in :literal:`num2str`, :literal:`matrix`, :literal:`complex` and :literal:`mtable`. (default: :literal:`"% -.10g"`).

**prteps**
	A *number* specifying the smallest coefficient printed by the :literal:`tpsa` and the :literal:`damap`. (default: :const:`1e-14`).

**hdrwidth**, **colwidth**
	A *number* specifying the width of the names of the header and of the columns of the :literal:`mtable` when written. (default: :const:`18`).

**nocharge**
	A *logical* specifying that the beams created afterward replace their particle of charge :math:`q` and mass :math:`m` by the equivalent particle of charge :const:`1` and mass :math:`m/|q|` (energies per unit charge, :literal:`nchg` :math:`=|q|`, :literal:`echarge` the sign of :math:`q` for the electric fields and the beam-beam), i.e. the convention of MAD-X for its lattices, see :doc:`beam <mad_gen_beam>`. (default: :const:`false`).

**nocavglk**
	A *logical* specifying to integrate the thick RF elements with the kicks of the Yoshida scheme (as PTC) instead of the Gauss-Legendre kicks, which integrate the RF phase running in each slice, see :doc:`Integrators <mad_phy_integrators>`. (default: :const:`false`).

**noradcor**
	A *logical* specifying to not apply the end correction of Euler-Maclaurin to the damping kicks of the radiation, i.e. to integrate the damping along the bodies by the trapezoidal rule (order 2 in the slices instead of 4), the correction being otherwise applied where it is significant, see :doc:`Radiation <mad_phy_radiation>`. (default: :const:`false`).

**dontstab**
	A *logical* specifying to not stabilize the linear part of the one-turn map in :func:`normal` of :doc:`gphys <mad_mod_gphys>` (used by :var:`twiss`), i.e. to keep the transverse coupling blocks whose terms are all below :literal:`stab_tol` :math:`=10^{-16}` (numerical noise, e.g. equal tunes without coupling). The closed orbit search of :var:`cofind` does not use it. (default: :const:`false`).

**dontsymp**
	A *logical* specifying to not symplectify the linear part of the one-turn map in :func:`normal`, which is otherwise symplectified (method of L. Healey) when its symplectic deviation is between :literal:`symp_tol` :math:`=10^{-12}` and :literal:`damp_tol` :math:`=10^{-8}`; a deviation above :literal:`symp_tol` is printed in both cases, and a deviation above :literal:`damp_tol` is a damped map (radiation), never symplectified. The damap itself is never changed. (default: :const:`false`).

**kckorbit**
	A *logical* enabling the orbit kick of all the :literal:`wire` and :literal:`beambeam` elements, see :doc:`elements <mad_gen_elements>`. An element is kicked if its attribute :literal:`kckorbit` or the option is true, i.e. :literal:`kckorbit=false` on an element does not disable the option. Without orbit kick, the particles are unchanged and the damaps get the kick without its constant part. (default: :const:`false`).

**eigen123**
	A *logical* specifying to assign the eigenmodes to the planes by scanning the planes in the order 1, 2, 3 instead of 2, 1, 3, each plane taking the pair of eigenvectors with the largest content in its rows among the pairs not yet taken, which matters only for strongly coupled maps. (default: :const:`false`).

**q3chk**
	A *logical* specifying to check also the fractional tune :literal:`q3` against the eigentune of the longitudinal mode in :var:`twiss`, which warns when the fractional tunes from the phase advances and the eigentunes of the one-turn map differ by more than :const:`1e-6` (modulo 1). (default: :const:`false`).

**madxenv**
	A *logical* or the :literal:`MADX` environment, set inside the MAD-X environment, see :doc:`MADX <mad_gen_madx>`. (default: :const:`false`).

**debug**
	A *number* specifying the trace level, see :literal:`trace` and the command line option :literal:`-Mt`. (default: :const:`0`).

**location**
	A *number* (or *logical*) specifying to print the location of the traces, see the command line option :literal:`-MT`. (default: :const:`0`).

For example:

.. code-block:: lua

    local option in MAD
    local num2str in MAD.utility
    local fmt = option.numfmt
    option.numfmt = "%.4f"
    print(num2str(math.pi))                     -- 3.1416
    option.numfmt = fmt                         -- restore
