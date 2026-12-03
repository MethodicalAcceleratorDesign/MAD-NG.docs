Beams
=====
.. _ch.gen.beam:

The :var:`beam` object is the *root object* of beams that store information relative to particles and particle beams. It also provides a simple interface to the particles and nuclei database.

The :var:`beam` module extends the :doc:`typeid <mad_mod_types>` module with the :func:`is_beam` *function*, which returns :const:`true` if its argument is a :var:`beam` object, :const:`false` otherwise.

Attributes
----------

The :var:`beam` *object* provides the following attributes:

**particle**
	 A *string* specifying the name of the particle. (default: :literal:`"positron"`).

**mass**
	 A *number* specifying the energy-mass :math:`mc^2` of the particle [GeV]. (default: :literal:`emass`, the mass of the positron).

**charge**
	 A *number* specifying the charge of the particle in [q] unit of :literal:`qelect`, i.e. a signed integer. [#f1]_ (default: :const:`1`).

**spin**
	 A *number* specifying the spin of the particle, i.e. a half integer in :math:`[0,2]`. (default: :const:`1/2`).

**nchg**
	 A *number* specifying the number of unit charges merged by the option :var:`nocharge`, i.e. :math:`|q|` of the particle for a beam created with :var:`nocharge`, :const:`1` otherwise (readonly). (default: :const:`1`).

**echarge**
	 A *number* specifying the charge seen by the electric fields of the electrostatic separators and by the beam-beam, i.e. the sign of :math:`q` for a beam created with :var:`nocharge`, :literal:`charge` otherwise (readonly). (default: :const:`1`).

**emrad**
	 A *lambda* returning the electromagnetic radius of the particle [m], 

	 :math:`\mathrm{emrad} = \mathrm{krad_GeV}\times\mathrm{charge}^2\times\mathrm{nchg}/\mathrm{mass}` where :math:`\mathrm{krad_GeV} = 10^{-9} (4 \pi\varepsilon_0)^{-1} q`.

**aphot**
	 A *lambda* returning the average number of photons emitted per radian of bending [1/rad], 

	 :math:`\mathrm{aphot} = \mathrm{kpht_GeV}\times(\mathrm{charge}\times\mathrm{nchg})^2\times\mathrm{betgam}` where :math:`\mathrm{kpht_GeV}` :math:`= \frac{5}{2\sqrt{3}}` :math:`\mathrm{krad_GeV}` :math:`(\hbar c)^{-1}`.

**energy**
	 A *number* specifying the particle energy [GeV]. (default: :const:`1`).

**pc**
	 A *lambda* returning the particle momentum times the speed of light [GeV],

	 :math:`\mathrm{pc} = (\mathrm{energy}^2 - \mathrm{mass}^2)^{\frac{1}{2}}`.

**beta**
	 A *lambda* returning the particle relativistic :math:`\beta=\frac{v}{c}`,

	 :math:`\mathrm{beta} = (1 - (\mathrm{mass}/\mathrm{energy})^2)^{\frac{1}{2}}`.

**gamma**
	 A *lambda* returning the particle Lorentz factor :math:`\gamma=(1-\beta^2)^{-\frac{1}{2}}`,

	 :math:`\mathrm{gamma} = \mathrm{energy}/\mathrm{mass}`.

**betgam**
	 A *lambda* returning the product :math:`\beta\gamma`,

	 :math:`\mathrm{betgam} = (\mathrm{gamma}^2 - 1)^\frac{1}{2}`.

**pc2**
	 A *lambda* returning :math:`\mathrm{pc}^2`, avoiding the square root.

**beta2**
	 A *lambda* returning :math:`\mathrm{beta}^2`, avoiding the square root.

**betgam2**
	 A *lambda* returning :math:`\mathrm{betgam}^2`, avoiding the square root.

**brho**
	 A *lambda* returning the magnetic rigidity [T.m], 

	 :literal:`brho = GeV_c * pc/|charge|` where :literal:`GeV_c` = :math:`10^{9}/c`

**ex**
	 A *number* specifying the horizontal emittance :math:`\epsilon_x` [m]. (default: :const:`1`).

**ey**
	 A *number* specifying the vertical emittance :math:`\epsilon_y` [m]. (default: :const:`1`).

**et**
	 A *number* specifying the longitudinal emittance :math:`\epsilon_t` [m]. (default: :const:`1e-3`).

**exn**
	 A *lambda* returning the normalized horizontal emittance [m], 

	 :expr:`exn = ex * betgam`.

**eyn**
	 A *lambda* returning the normalized vertical emittance [m], 

	 :expr:`eyn = ey * betgam`.

**etn**
	 A *lambda* returning the normalized longitudinal emittance [m], 

	 :expr:`etn = et * betgam`.

**nbunch**
	 A *number* specifying the number of particle bunches in the machine. (default: :const:`0`).

**npart**
	 A *number* specifying the number of particles per bunch. (default: :const:`0`).

**sigt**
	 A *number* specifying the bunch length :math:`c \sigma_t` [m]. (default: :const:`1`).

**sige**
	 A *number* specifying the relative energy spread :math:`\sigma_E/E`. (default: :const:`1e-3`).


The :var:`beam` *object* also implements a special protect-and-update mechanism for its attributes to ensure consistency and precedence between the physical quantities stored internally:

*	 The following attributes are *read-only*, i.e. writing to them triggers an error:
		
		:literal:`mass, charge, spin, emrad, aphot`

*	 The following attributes are *read-write*, i.e. hold values, with their accepted numerical ranges:
		
		:literal:`particle, energy` :math:`>` :var:`mass`,
		:literal:`ex` :math:`>0`, :literal:`ey` :math:`>0`, :literal:`et` :math:`>0`,
		:literal:`nbunch` :math:`>0`, :literal:`npart` :math:`>0`, :literal:`sigt` :math:`>0`, :literal:`sige` :math:`>0`.

*	 The following attributes are *read-update*, i.e. setting these attributes update the :literal:`energy`, with their accepted numerical ranges:
		
		:literal:`pc` :math:`>0`, :math:`0.9>` :literal:`beta` :math:`>0`, :literal:`gamma` :math:`>1`, :literal:`betgam` :math:`>0.1`, :literal:`brho` :math:`>0`. The limits on :literal:`beta`, :literal:`gamma` and :literal:`betgam` ensure an accurate energy, and require a massive particle (and a charged particle for :literal:`brho`).

*	 The following attributes are *read-update*, i.e. setting these attributes update the emittances :literal:`ex`, :literal:`ey`, and :literal:`et` respectively, with their accepted numerical ranges:
		
		:literal:`exn` :math:`>0`, :literal:`eyn` :math:`>0`, :literal:`etn` :math:`>0`.

*	 The attributes :literal:`pc2`, :literal:`beta2` and :literal:`betgam2` are derived quantities that must not be set: setting them is not checked and breaks the consistency with :literal:`energy`.

*	 The values are checked when they are set, an invalid value raises an error, e.g. an energy below the mass of the particle. Changing the particle checks that the energy stays above the new mass.

When a beam is created or updated with several attributes, they are processed in a fixed order: first :literal:`particle` (and the new particle definition if :literal:`mass` is given), then :literal:`emrad`, :literal:`aphot`, :literal:`energy`, :literal:`pc`, :literal:`beta`, :literal:`gamma`, :literal:`betgam`, :literal:`brho`, :literal:`ex`, :literal:`ey`, :literal:`et`, :literal:`exn`, :literal:`eyn`, :literal:`etn`, :literal:`nbunch`, :literal:`npart`, :literal:`sigt`, :literal:`sige`, and finally the other attributes. Hence the last quantity of this list wins when several of them define the energy, e.g. :expr:`beam { energy=10, pc=20 }` gives :expr:`pc=20`.

Methods
-------

The :var:`beam` object provides the following methods:

**new_particle**
	 A *method*	:literal:`(particle, mass, charge, [spin])` creating new particles or nuclei and store them in the particles database. The arguments specify in order the new :literal:`particle`'s name, energy-:var:`mass` [GeV] (:math:`\geq 0`), :var:`charge` [q] (integer), and :var:`spin` (half integer in :math:`[0,2]`, default: :const:`0`). These arguments can also be grouped into a *table* with same attribute names as the argument names and passed as the solely argument. Defining again an existing particle with the same properties is ignored, with different properties raises an error. It returns :literal:`self`.

**set_variables**
	 A *method*	:literal:`(set)` returning :literal:`self` with the attributes set to the pairs (*key*, *value*) contained in :literal:`set`. This method overrides the original one to implement the special protect-and-update mechanism, with the order of the updates described above. It also creates new particle on-the-fly if the :var:`mass` and the :var:`charge` are defined, and then select it. Without :var:`mass`, a :var:`charge` or a :var:`spin` in :literal:`set` raises the readonly error, as the assignment, and so do :literal:`nchg` and :literal:`echarge`. Shortcut :literal:`setvar`.

**showdb**
	 A *method*	:literal:`([file])` displaying the content of the particles database (name, mass [GeV], charge and spin) to :literal:`file` (default: :literal:`io.stdout`). It returns :literal:`self`.

Creation and update
-------------------

A beam is created by calling the :var:`beam` object (or another beam) with a *table* of attributes, e.g. :expr:`beam 'lhcbeam' { particle='proton', energy=6800 }`, which are processed with the special protect-and-update mechanism described above, creating the new particle on-the-fly if the :var:`mass` and the :var:`charge` are defined. A beam created with the :var:`charge` without :var:`mass`, e.g. :expr:`beam { charge=-1 }` or :expr:`beam { particle='proton', charge=-1 }`, is the particle of the beam (given, or of the parent beam) with this charge, as for the update of :var:`particle`: :literal:`mass` is the mass of the particle divided by :literal:`nchg`, :literal:`nchg` is :math:`|q|` with :var:`nocharge` and :const:`1` otherwise, :literal:`charge` is :math:`q` (:math:`|q|/` :literal:`nchg` with :var:`nocharge`) and :literal:`echarge` is :math:`q/` :literal:`nchg`, the charge remaining readonly afterwards. E.g. :expr:`beam { charge=-1 }` and :expr:`beam { particle='electron' }` give the same kick in a separator, bit for bit. Assigning an attribute of a beam, e.g. :expr:`b.pc = 450`, follows the same mechanism. The new beam inherits the values of its parent beam not specified in the table.

Particles database
------------------

The :var:`beam` *object* manages the particles database, which is shared by all :var:`beam` instances. The default set of supported particles is: 

		photon, electron, positron, proton, antiproton, neutron, antineutron, ion, muon, 
		antimuon, deuteron, antideuteron, negmuon (=muon), posmuon (=antimuon).

with the masses of the :doc:`constants <mad_mod_const>` module (:literal:`emass`, :literal:`pmass`, :literal:`nmass`, :literal:`mumass`, :literal:`deumass`), the charges :const:`0` (photon, neutron, antineutron), :const:`+1` (positron, proton, ion, antimuon, deuteron) or :const:`-1` (electron, antiproton, muon, antideuteron), and the spins :const:`1` (photon, deuteron, antideuteron) or :const:`1/2` (others). The particle :literal:`ion` has the mass of the neutron and the charge :const:`+1`, i.e. a nucleon of charge one.

New particles can be added to the database, either explicitly using the :literal:`new_particle` method, or by creating or updating a beam *object* and specifying all the attributes of a particle, i.e. :literal:`particle`'s name, :var:`charge`, :var:`mass`, and (optional) :var:`spin`:

.. code-block:: lua
	
	local beam in MAD
	local nmass, pmass, mumass in MAD.constant
	
	-- create a new particle
	beam:new_particle{ particle='mymuon', mass=mumass, charge=-1, spin=1/2 }
	
	-- create a new beam and a new nucleus
	-- (the energy must be above the mass, default energy is 1 GeV)
	-- (mass of the nucleus, not the sum of its nucleons 82*pmass+126*nmass)
	local pbbeam = beam { particle='pb208', mass=193.68715, charge=82,
	                      energy=82*6800 }

The particles database can be displayed with the :func:`showdb` method at any time from any beam:

.. code-block:: lua
	
	beam:showdb()  -- check that both, mymuon and pb208 are in the database.

Particle charges
----------------

The strengths of the elements are normalized by the reference momentum :math:`P_0/e` of a unit charge, and every kick is multiplied by the charge :math:`q` of the particle: the magnetic kicks, the electric fields of the separators, the RF cavities (:math:`qV/P_0c`), the beam-beam, and the synchrotron radiation (:math:`q^2/m`), as in PTC. The strengths of the sbends default to their curvature, :literal:`k0 = angle/l`, i.e. for a positive unit charge.

MAD-X normalizes the strengths by the rigidity :math:`P_0/q` of the beam, i.e. they are the strengths seen by the beam: its magnetic kicks and RF cavities ignore the charge (only the sign :literal:`bv` of the beam), while its electrostatic separators, its radiation (:literal:`arad`) and its beam-beam use it. MADX-PTC receives the charge :const:`1` by default (:literal:`ptc_setswitch, nocharge=true`), and the charge of the beam with :literal:`nocharge=false`. Hence a MAD-X lattice of particles of charge :math:`Z` needs in MAD-NG every magnetic strength divided by :math:`Z`, including :literal:`k0 = angle/(l Z)` of the sbends, the voltages and the electric fields being unchanged, or a beam created with the option :var:`nocharge` described below, see also the section Ions of the chapter :doc:`MADX <mad_gen_madx>`.

The global option :var:`nocharge` makes the MAD-X lattices usable unchanged. A beam created with :expr:`option.nocharge=true` replaces the particle of charge :math:`q \neq 0` and mass :math:`m` by the equivalent particle of charge :const:`1` and mass :math:`m/|q|`, with :literal:`nchg` :math:`=|q|` and :literal:`echarge` the sign of :math:`q`. Its energies are per unit charge, i.e. :literal:`energy` :math:`=E/|q|` and :literal:`pc` :math:`=P_0c/|q|`, while :literal:`beta`, :literal:`gamma`, :literal:`brho`, :literal:`emrad` and :literal:`aphot` are those of the particle, hence:

- the magnetic kicks and the RF cavities use the charge :const:`1`, i.e. the strengths are those seen by the beam and the sign of the charge is removed, as in MAD-X;
- the electrostatic separators and the beam-beam use :literal:`echarge`, i.e. the sign of the charge is kept, e.g. an electron has :literal:`charge=1` and :literal:`echarge=-1`;
- the synchrotron radiation is that of the particle (charge and mass), and the energy of the emitted photons is multiplied by :literal:`nchg`;
- the energy change :literal:`dnrj` of :var:`changenrj` is per unit charge.

E.g. for the ions :math:`^{208}\mathrm{Pb}^{82+}` of :math:`82\times 6800` GeV, the beam of the ions with the strengths divided by :const:`82` and the beam created with :var:`nocharge` with the strengths of MAD-X give the same final coordinates bit for bit, for a line of an sbend (2 m, 10 mrad), a quadrupole (1 m, :math:`k_1=0.02`), a sextupole (1 m, :math:`k_2=0.5`), a separator (1 m, 1 and -0.5 MV/m) and an RF cavity (1 m, 16 MV, 400 MHz, :literal:`lag=0.1`) and the particle :math:`(x,p_x,y,p_y,t,p_t) = (10^{-3}, -10^{-5}, 5\cdot 10^{-4}, 2\cdot 10^{-5}, 10^{-2}, 10^{-4})`. They also radiate the same energy, :math:`4.4338\cdot 10^{-4}` GeV in an sbend of 10 m and 0.1 rad, equal to :math:`\frac{2}{3} r_c m\beta^3\gamma^4 h^2 L` to :math:`5\cdot 10^{-10}`. The option acts on the beams created after it is set, and does not change the beams created before, as shown by the following example:

.. code-block:: lua
	
	local beam, option in MAD
	local beam1 = beam { particle="electron" } -- beam with negative charge
	print(beam1.charge, beam1.echarge, option.nocharge) -- display: -1 -1 false
	
	option.nocharge = true                     -- MAD-X convention of the charges
	local beam2 = beam { particle="electron" } -- beam with negative charge
	print(beam2.charge, beam2.echarge, option.nocharge) -- display:  1 -1 true
	
	-- beam1 was created before nocharge activation...
	print(beam1.charge, beam1.echarge, option.nocharge) -- display: -1 -1 true

This approach ensures consistency of beams behavior during their entire lifetime. [#f2]_ 

Examples
--------

The following code snippet creates the LHC lead beams made of bare nuclei :math:`^{208}\mathrm{Pb}^{82+}` of :math:`82\times 6800` GeV, the beam of the ions for the lattices of MAD-NG and the equivalent beam created with :var:`nocharge` for the lattices of MAD-X, e.g. :literal:`MADX.lhcb1`, whose strengths are those seen by the beam:

.. code-block:: lua
	
	local beam, option in MAD
	local amass in MAD.constant
	local pbmass = 193.68715 -- mass of the nucleus [GeV]
	
	-- beam of the ions, for the strengths normalized to a unit charge (MAD-NG)
	local pb = beam 'Pb208' { particle='pb208', mass=pbmass, charge=82, energy=82*6800 }
	
	-- equivalent beam, for the strengths seen by the beam (MAD-X), energy per charge
	option.nocharge = true
	local pbx = beam 'Pb208x' { particle='pb208', energy=6800 }
	option.nocharge = false
	
	-- print the mass in GeV and in unified atomic mass, and the rigidities.
	-- display: 193.68715  207.93169757791  22682.35710507  22682.35710507
	print(pb.mass, pb.mass/amass, pb.brho, pbx.brho)
	-- display: 1  1  82  2.3620384146341  6800
	print(pbx.charge, pbx.echarge, pbx.nchg, pbx.mass, pbx.energy)

Verified properties
-------------------

For electrons, protons, muons and deuterons at :math:`\gamma = 1.001, 2, 480, 7460`, the attributes :literal:`pc`, :literal:`gamma`, :literal:`beta`, :literal:`betgam` and :literal:`brho` agree with :math:`pc=\sqrt{E^2-m^2}`, :math:`\gamma=E/m`, :math:`\beta=pc/E`, :math:`\beta\gamma=pc/m` and :math:`B\rho = pc/(c\,|q|)` (reference in 50 digits) to :math:`1.3\cdot 10^{-16}` for :literal:`pc`, :literal:`gamma` and :literal:`brho`, and to :math:`1.5\cdot 10^{-14}` for :literal:`beta` and :math:`4\cdot 10^{-14}` for :literal:`betgam`, i.e. the rounding of :math:`\gamma` amplified by :math:`1/(\gamma^2-1)` at :math:`\gamma=1.001`. The conversions :func:`dp2pt`, :func:`pt2dp` and :func:`pt2beta` of :doc:`gphys <mad_mod_gphys>` agree with :math:`p_t = \sqrt{(1+\delta)^2 + 1/(\beta_0\gamma_0)^2} - 1/\beta_0` and :math:`\beta = \beta_0(1+\delta)/(1+\beta_0 p_t)` to :math:`2.6\cdot 10^{-16}` for :math:`\delta` from :math:`-0.1` to :math:`0.3` and the same :math:`\gamma_0` (protons). The radiation constants derive from :const:`epsilon0` of CODATA 2018: :literal:`emrad` of the electron equals :const:`eradius` to :math:`6\cdot 10^{-12}` (and scales as :math:`q^2/m` for the other particles), and :literal:`aphot` equals :math:`\frac{5}{2\sqrt{3}}\alpha\,\beta\gamma` with :const:`alphaem` to :math:`3\cdot 10^{-12}`. The option :literal:`nocharge` is verified in the section Particle charges above.

.. rubric:: Footnotes

.. [#f1] The :var:`qelect` value is defined in the :doc:`mad_mod_const` module.
.. [#f2] The option :var:`rbarc` in MAD-X is too volatile and does not ensure such consistency...
