.. _ch.prg.cmd:

Commands
========

The commands (e.g. :var:`survey`, :var:`track`, :var:`twiss`, :var:`match`) are objects, and calling a command with a *table* of attributes creates a child and executes it. A user can derive a command with other default attributes, or write a new one for a frequent analysis.

Default Attributes
------------------

A setup used many times is kept in a command that is not executed (:literal:`exec=false`). Its children are executed, with the attributes they do not set read from it:

.. code-block:: mad

    local sequence, beam, twiss in MAD
    local quadrupole in MAD.element
    local seq = sequence 'fodo' { l=10, refer='entry', beam=beam { particle='proton', energy=450 },
      quadrupole 'qf' { at=0, l=1, k1=0.3 }, quadrupole 'qd' { at=5, l=1, k1=-0.28 } }

    local mytwiss = twiss { exec=false, sequence=seq, method=4, nslice=2 }
    local t1 = mytwiss { }
    local t2 = mytwiss { deltap=1e-2 }
    print(string.format("%.8f %.8f", t1.q1, t2.q1))       -- 0.25095791 0.24796577

Adding Commands
---------------

A new command is created from :literal:`command` with its default attributes and the function :literal:`exec`, called with the child as argument. Its results are the results of the call. The following command computes the tunes of a sequence for a list of :literal:`deltap`:

.. code-block:: mad

    local command, twiss in MAD
    local printf in MAD.utility

    local function exec (self)
      local res = {}
      for i,dp in ipairs(self.deltap) do
        local tw = twiss { exec=false } :copy_variables(self) { deltap=dp }
        res[i] = { deltap=dp, q1=tw.q1, q2=tw.q2 }
      end
      return res
    end

    local tunescan = command 'tunescan' {
      sequence=nil, beam=nil, method=nil, nslice=nil,     -- given to twiss
      deltap={0},                                         -- own attribute
      exec=exec,
      __attr={'sequence', 'beam', 'method', 'nslice'},
    } :set_readonly()

    for _,r in ipairs(tunescan { sequence=seq, deltap={-1e-2, 0, 1e-2} }) do
      printf("%+.0e  %.8f  %.8f\n", r.deltap, r.q1, r.q2)
    end
    -- -1e-02  0.25403970  0.22272047
    -- +0e+00  0.25095791  0.21988593
    -- +1e-02  0.24796577  0.21712755

The sequence is the one of the first example. The tunes are those of the trace of the product of the matrices of the quadrupoles, of strength :math:`k_1/(1+\delta_p)`, and of the drifts, with the same digits.

The method :literal:`copy_variables` gives to :var:`twiss` the attributes listed in :literal:`__attr`, see :doc:`Objects <mad_gen_object>`. Any command can then be built on the others, and it accepts the attributes of the command it uses.

Rules
-----

- :literal:`exec=func` defines (or overrides) the function executed by the children. The results of the function are returned by the call.
- :literal:`exec=false` creates the child without executing it.
- The attributes are inherited, hence the defaults can be set at any level.
- The reference commands are read-only, and the new commands should be made read-only with :literal:`:set_readonly()` to protect their default attributes.
- Executing a command without :literal:`exec` raises an error.
- The function :literal:`is_command` of the module :doc:`typeid <mad_mod_types>` identifies the commands.
