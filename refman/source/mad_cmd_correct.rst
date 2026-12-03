Correct
=======
.. _ch.cmd.correct:

The :var:`correct` command (i.e. orbit correction) provides a simple interface to compute the orbit steering correction and setup the kickers of the sequences from the analysis of their :var:`track` and :var:`twiss` mtables.

.. code-block::
	:caption: Synopsis of the :var:`correct` command with default setup.
	:name: fig-correct-synop

	mlst = correct {
		sequence=nil,	-- sequence(s) (required)
		range=nil,  	-- sequence(s) range(s) (or whole sequence(s))
		model=nil,  	-- mtable(s) with twiss functions (required)
		orbit=nil,  	-- mtable(s) with measured orbit(s), or use model
		target=nil,  	-- mtable(s) with target orbit(s), or zero orbit
		kind='ring',  	-- 'line' or 'ring'
		plane='xy',  	-- 'x', 'y' or 'xy'
		method='micado',-- 'LSQ', 'SVD' or 'MICADO'
		ncor=0,  	-- number of correctors to consider by method, 0=all
		tol=1e-8,  	-- rms tolerance on the orbit
		units=1,  	-- divisor of the orbits to convert them in [m]
		corcnd=false,  	-- precond of correctors using 'svdcnd' or 'pcacnd'
		corcut=0,  	-- value to threshold singular values in precond
		cortol=0,  	-- value to threshold correctors in svdcnd
		corset=true,  	-- update correctors correction strengths
		monon=false,  	-- fraction (0<?<=1) of randomly available monitors
		moncut=false,  	-- cut monitors above moncut sigmas
		monerr=false,  	-- 1: use mredx and mredy offset errors of monitors
				-- 2: use mresx and mresy scaling errors of monitors
				-- 3: use both kinds of errors of monitors
		info=nil,  	-- information level (output on terminal)
		debug=nil, 	-- debug information level (output on terminal)
	}

.. _sec.correct.synop:

Command synopsis
----------------

The :var:`correct` command format is summarized in :numref:`fig-correct-synop`, including the default setup of the attributes. The command collects the monitors and the correctors (kickers) of the sequences that are not disabled, builds the linear response matrix of the monitors readings to the kicks of the correctors from the optical functions of the model, and solves the system to cancel the difference between the orbit and the target at the monitors. The monitors of the plane :math:`x` are the elements of kind :literal:`monitor` and :literal:`hmonitor`, and its correctors are the elements of kind :literal:`kicker` and :literal:`hkicker`, while the plane :math:`y` uses the kinds :literal:`monitor`, :literal:`vmonitor`, :literal:`kicker` and :literal:`vkicker`. The correctors of the same name share one strength, in a sequence or between several sequences, e.g. the copies of a repeated cell: they are one unknown and receive the same correction. To correct them separately, give them distinct names, e.g. :expr:`seq:unique('%s.%d')`.

The :var:`correct` command supports the following attributes:

.. _correct.attr:

**sequence**
	The *sequence* (or a list of *sequence*) to analyze. (no default, required).

	Example: :expr:`sequence = lhcb1`.

**range**
	A *range* (or a list of *range*) specifying the span of the sequence to analyze. If no range is provided, the command uses the whole sequence. (default: :const:`nil`).

	Example: :expr:`range = "S.DS.L8.B1/E.DS.R8.B1"`.

**model**
	A *mtable* (or a list of *mtable*) of the :var:`twiss` command providing the elements, the optical functions and the tunes of the corresponding sequences, used to build the response matrix. Each monitor and corrector must be present in the model, and the beam of the model (header :literal:`particle` and :literal:`energy`) must be charged. (no default, required).

	Example: :expr:`model = twmtbl`.

**orbit**
	A *mtable* (or a list of *mtable*) providing :var:`track`-like information, i.e. the columns :literal:`x` and :literal:`y` of the measured orbits at the monitors of the corresponding sequences. If this attribute is :const:`nil`, the orbit of the model is used. (default: :const:`nil`).

	Example: :expr:`orbit = tkmtbl`.

**target**
	A *mtable* (or a list of *mtable*) providing :var:`track`-like information, i.e. the columns :literal:`x` and :literal:`y` of the target orbits at the monitors of the corresponding sequences. If this attribute is :const:`nil`, the target is the zero orbit. (default: :const:`nil`).

	Example: :expr:`target = tgmtbl`.

**kind**
	A *string* specifying the kind of correction to apply among :literal:`'line'` or :literal:`'ring'`. The kind :literal:`'line'` takes care of the causality between monitors and correctors, i.e. a corrector acts only on the monitors downstream in the direction of the model, with the response :math:`\sqrt{\beta_i\beta_j}\sin(2\pi|\mu_i-\mu_j|)`, while the kind :literal:`'ring'` considers the system as periodic with the response :math:`\sqrt{\beta_i\beta_j}\cos(2\pi|\mu_i-\mu_j|-\pi Q)/(2\sin\pi Q)`. (default: :literal:`'ring'`).

	Example: :expr:`kind = 'line'`.

**plane**
	A *string* specifying the plane to correct among :literal:`'x'`, :literal:`'y'` and :literal:`'xy'`. The planes are corrected independently. (default: :literal:`'xy'`).

	Example: :expr:`plane = 'x'`.

**method**
	A *string* specifying the method to use for correcting the orbit among :literal:`'LSQ'`, :literal:`'SVD'` or :literal:`'MICADO'` (case insensitive). These methods correspond to the solvers used from the :doc:`linear algebra <mad_mod_linalg>` module to find the orbit correction, namely :literal:`solve`, :literal:`ssolve` or :literal:`nsolve`, whose names are also accepted. (default: :literal:`'micado'`).

	Example: :expr:`method = 'svd'`.

**ncor**
	A *number* specifying the number of correctors to consider with the method :literal:`'micado'`, zero meaning all available correctors. (default: :const:`0`).

	Example: :expr:`ncor = 4`.

**tol**
	A *number* specifying the rms tolerance on the residuals for the orbit correction [m], passed to the solver. (default: :const:`1e-8`).

	Example: :expr:`tol = 1e-6`.

**units**
	A *number* specifying the divisor of the coordinates of :literal:`orbit` and :literal:`target` to convert them in [m], e.g. :const:`1e3` for orbits in [mm]. (default: :const:`1`).

	Example: :expr:`units = 1e3`, i.e. the orbits are in [mm].

**corcnd**
	A *logical* or a *string* specifying the method to use among :literal:`'svdcnd'` and :literal:`'pcacnd'` from the :doc:`linear algebra <mad_mod_linalg>` module for the preconditioning of the system, i.e. to remove the correctors that are (nearly) linearly dependent before the correction. The value :const:`true` corresponds to :literal:`'svdcnd'`. (default: :const:`false`).

	Example: :expr:`corcnd = 'pcacnd'`.

**corcut**
	A *number* specifying the threshold for the singular values to pass to the :literal:`svdcnd` and :literal:`pcacnd` methods for the preconditioning of the system. (default: :const:`0`).

	Example: :expr:`corcut = 1e-6`.

**cortol**
	A *number* specifying the threshold for the correctors to pass to the :literal:`svdcnd` method for the preconditioning of the system. (default: :const:`0`).

	Example: :expr:`cortol = 1e-8`.

**corset**
	A *logical* specifying to update the correction strengths of the correctors in the sequences, i.e. the attributes :literal:`chkck` (plane :math:`x`) and :literal:`cvkck` (plane :math:`y`) of the kickers are incremented by the correction [rad], see :doc:`elements <mad_gen_elements>`. (default: :const:`true`).

	Example: :expr:`corset = false`.

**monon**
	A *number* in :math:`]0,1]` specifying a fraction of available monitors selected from a uniform RNG, i.e. each monitor is dropped with the probability :literal:`1-monon`. (default: :const:`false`).

	Example: :expr:`monon = 0.8`, keep 80% of the monitors.

**moncut**
	A *number* specifying a threshold in number of standard deviations to cut the monitors considered as outliers, i.e. those with a normalized orbit :math:`q/\sqrt{\beta}` farther than :literal:`moncut` standard deviations from the mean. (default: :const:`false`).

	Example: :expr:`moncut = 2`, cut monitors above :math:`2\sigma`.

**monerr**
	A *number* in :const:`0..3` specifying the type of monitor reading errors to consider from the attribute :literal:`merr` of the monitors (a *mappable*): :const:`1` uses the offset errors :literal:`mredx` and :literal:`mredy` [m] and rotates the readings by the :literal:`tilt` of the monitor, :const:`2` uses the relative scaling errors :literal:`mresx` and :literal:`mresy`, :const:`3` uses both (scaling first). (default: :const:`false`).

	Example: :expr:`monerr = 3`.

**info**
	A *number* specifying the information level to control the verbosity of the output on the console, e.g. :const:`1` prints the numbers of monitors and correctors, the rank of the system and the summary of the orbit before and after correction (average, standard deviation, rms and peak-to-peak in [mm]). (default: :const:`nil`).

	Example: :expr:`info = 2`.

**debug**
	A *number* specifying the debug level to perform extra assertions and to control the verbosity of the output on the console. (default: :const:`nil`).

	Example: :expr:`debug = 2`.


The :var:`correct` command returns the following object:

:literal:`mlst`
	A *mtable* (or a list of *mtable*) corresponding to the TFS table of the :var:`correct` command, one per sequence sorted by :math:`s`-positions. It is a list when multiple sequences are corrected together.

Correct mtable
--------------
.. _sec.correct.mtable:

The :var:`correct` command returns a *mtable* where the information described hereafter is the default list of fields written to the TFS files. [#f1]_

The header of the *mtable* contains the fields in the default order:

**name**
	The name of the sequence, i.e. :literal:`seq.name`.
**type**
	The type of the *mtable*, i.e. :literal:`"correct"`.
**origin**
	The origin of the application that created the *mtable*, e.g. :literal:`"MAD 1.2.0 OSX 64"`.
**date**
	The date of the creation of the *mtable*, e.g. :literal:`"16/11/26"`.
**time**
	The time of the creation of the *mtable*, e.g. :literal:`"19:18:36"`.
**refcol**
	The reference *column* for the *mtable* dictionary, i.e. :literal:`"name"`.

The *mtable* has also the attributes :literal:`range` [#f2]_ and :literal:`__seq`, the *sequence* corrected. [#f3]_

The core of the *mtable* contains one row per monitor and per corrector, with the columns in the default order:

**name**
	The name of the element.
**kind**
	The kind of the element.
**s**
	The :math:`s`-position of the element in the model [m].
**l**
	The length of the element in the model [m].
**x_old**
	The coordinate :math:`x` at the monitor before correction [m], i.e. the orbit, :const:`0` for a corrector.
**y_old**
	The coordinate :math:`y` at the monitor before correction [m].
**x**
	The predicted coordinate :math:`x` at the monitor after correction [m].
**y**
	The predicted coordinate :math:`y` at the monitor after correction [m].
**hkick_old**
	The total horizontal kick of the corrector before correction [rad], i.e. :literal:`hkick+chkck`, :const:`0` for a monitor.
**vkick_old**
	The total vertical kick of the corrector before correction [rad], i.e. :literal:`vkick+cvkck`.
**hkick**
	The predicted total horizontal kick of the corrector after correction [rad].
**vkick**
	The predicted total vertical kick of the corrector after correction [rad].
**shared**
	A *logical* indicating if the corrector shares its strength with a previous one of the same name.
**eidx**
	The index of the element in the sequence.

The *mtable* has also the computed column :literal:`ename`, which returns the element of the sequence corresponding to the row. Note that :var:`correct` does not take into account the particles and damaps :literal:`id`\ s present in the (augmented) :var:`track` *mtable*, hence the provided tables should contain single particle or damap information.

Examples
--------

The following example builds a ring of 8 FODO cells with one monitor and one corrector per quadrupole, computes the model without orbit errors, adds two kicks, computes the perturbed orbit and corrects it with the method :literal:`'SVD'`:

.. code-block:: lua

    local sequence, beam, twiss, correct in MAD
    local quadrupole, sbend, hkicker, vkicker, monitor in MAD.element
    local printf in MAD.utility
    local els, ang = {}, 2*math.pi/16
    for c=0,7 do
      els[#els+1] = quadrupole('qf'..c) { at=10*c    , l=1, k1= 0.3 }
      els[#els+1] = monitor   ('bpf'..c){ at=10*c+1 }
      els[#els+1] = hkicker   ('ch'..c) { at=10*c+1.2 }
      els[#els+1] = sbend     ('ba'..c) { at=10*c+1.5, l=3, angle=ang }
      els[#els+1] = quadrupole('qd'..c) { at=10*c+5  , l=1, k1=-0.3 }
      els[#els+1] = monitor   ('bpd'..c){ at=10*c+6 }
      els[#els+1] = vkicker   ('cv'..c) { at=10*c+6.2 }
      els[#els+1] = sbend     ('bb'..c) { at=10*c+6.5, l=3, angle=ang }
    end
    local seq = sequence 'ring' { l=80, refer='entry', els }
    seq.beam = beam { particle='proton', energy=10 }

    local model = twiss { sequence=seq }            -- model without errors
    seq.ch2.kick, seq.cv5.kick = 1e-4, -2e-4        -- orbit errors
    local orbit = twiss { sequence=seq }            -- measured orbit
    local mtbl  = correct { sequence=seq, model=model, orbit=orbit, method='svd' }
    mtbl:print{'name','s','x_old','x','hkick_old','hkick'}
    local after = twiss { sequence=seq }            -- corrected orbit
    printf("%.4e %.4e %.4e %.4e\n", after.x:rms(), after.y:rms(), seq.ch2.chkck, seq.cv5.cvkck)
    -- 9.3878e-06 7.5160e-06 -9.7957e-05 2.0012e-04

Verified properties
-------------------

On the ring of the example above with the horizontal kicks :math:`10^{-5}` in :literal:`ch2` and :math:`-2\cdot 10^{-5}` in :literal:`ch5`, the correction with :literal:`method='LSQ'` and :literal:`plane='x'` was checked against an independent computation. That computation uses the response matrix built from the optics of the model,

.. math::

   R_{ij} = \sqrt{\beta_i\beta_j}\cos(2\pi|\mu_i-\mu_j| - \pi Q)/(2\sin\pi Q),

and the least squares solution of numpy:

- **Correctors:** the kicks of the 8 horizontal correctors agree with the solution of numpy to :math:`4\cdot 10^{-20}`, for kicks of :math:`2\cdot 10^{-5}`.
- **Corrected orbit:** the rms orbit at the 16 monitors decreases from :math:`7.6\cdot 10^{-5}` m to :math:`3.0\cdot 10^{-9}` m (:var:`twiss` after the correction). The linear prediction gives :math:`1.2\cdot 10^{-10}` m, the difference being the nonlinear part of the orbit response.

.. rubric:: Footnotes

.. [#f1] The output of mtable in TFS files can be fully customized by the user.
.. [#f2] This field is not saved in the TFS table by default.
.. [#f3] Fields and columns starting with two underscores are protected data and never saved to TFS files.
