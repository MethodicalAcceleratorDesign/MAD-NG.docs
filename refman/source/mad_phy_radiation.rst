Radiation
=========
.. _ch.phy.radia:

The synchrotron radiation of the particles and of the damaps, see also :doc:`Emittances <mad_cmd_emit>` and :doc:`Taper <mad_cmd_taper>`.

synrad
------

Synchrotron radiation models.

.. code-block:: lua

    track { ..., radiate='damping' }     -- or 'quantum', 'photon', with '+'
    twiss { ..., radiate=true }          -- damping, emittances ex, ey, et
    local srad_damp, srad_dampp, srad_save in MAD.synrad

The module synrad provides the synchrotron radiation actions installed by
track at the slices of the elements with a field (multipoles, curved
multipoles, solenoid), adapted from MAD-X [Latina, Burkhardt].

- 'damping' (or 'average') removes the average energy loss
  2/3 r gamma^3 (1+pt)^3 h^2 dl, the momenta px, py are scaled accordingly.
- 'quantum' draws the number of photons per slice from a Poisson
  distribution and their energies from the synchrotron spectrum (critical
  energy 3/2 hbar c gamma^3 h).
- 'photon' is 'quantum' with the tracking of the emitted photons (beam of
  particle 'photon', lost at the apertures). Their initial t is the emitting
  particle's t at the emission point.
- A '+' (e.g. 'damping+') radiates at both ends of each slice with a second
  pass of the slice from the radiated entry (more accurate for thick slices).
- Damaps can only track the damping radiation, twiss computes then the
  quantum excitation of the modes and the equilibrium emittances.
- taper sets the ktap of the elements from the radiation losses of the
  reference particle, see taper.
- info >= 3 prints the energy lost in each slice, with warnings when more
  than 2 (5) photons are emitted in a slice.

.. rubric:: Return values

The module synrad with the actions srad_damp (single pass), srad_dampp
(double pass, '+') and srad_save, called as act(elm, mflw, lw, islc).

.. rubric:: Raised errors

track triggers an error for an invalid radiate value, or for quantum or photon
radiation with damaps.

.. rubric:: Examples

.. code-block:: lua

    local sequence, beam, track in MAD
    local sbend in MAD.element
    local printf in MAD.utility
    local pi in math
    local seq = sequence 'ring' { l=40, refer='entry',
      sbend 'b1' { at= 0, l=5, angle=pi/2 }, sbend 'b2' { at=10, l=5, angle=pi/2},
      sbend 'b3' { at=20, l=5, angle=pi/2 }, sbend 'b4' { at=30, l=5, angle=pi/2},
    }
    seq.beam = beam { particle='positron', energy=1 }
    local mtbl = track { sequence=seq, radiate='damping' }
    local u0 = 8.846e-5*1^4/(5/(pi/2))         -- U0 = Cgamma E^4/rho [GeV]
    printf("%.5e %.5e\n", -mtbl.pt[#mtbl], u0) -- 2.77903e-05 2.77905e-05

synrad emittances
~~~~~~~~~~~~~~~~~

Equilibrium emittances and beam sizes.

twiss with radiate=true tracks the damaps with the damping radiation and
accumulates the quantum excitation of the modes along the ring: the header
attributes ex, ey, et are then the equilibrium emittances of the modes
(0 for an undamped mode), and beamsize=true gives the rms beam sizes sigx,
sigpx, sigy, sigpy, sigt, sigpt along the ring. chrom=true adds the
synchrotron integrals synch_1..synch_6, synch_8 and the damping partition
numbers jx, je (Jx = 1 - I4/I2, Je = 2 + I4/I2) computed from the optics.
The rf cavities must be present (6D) for the longitudinal emittance et.
The radiated one-turn map is not symplectic: twiss prints its symplectic
deviation.

.. rubric:: Examples

.. code-block:: lua

    -- tws = twiss { sequence=ring, radiate=true, chrom=true, beamsize=true }
    -- print(tws.ex, tws.ey, tws.et, tws.jx, tws.je, tws.sigx[1])

