.. _ch.prg.mod:

Modules
=======

A module is a file of MAD or Lua code returning the components it provides, e.g. functions, sequences, elements or commands, to share them between scripts.

Writing and Loading a Module
----------------------------

The following file :file:`mymod.mad` provides a function that creates a FODO cell:

.. code-block:: mad

    -- file mymod.mad
    local sequence, beam in MAD
    local quadrupole in MAD.element
    local M = {}

    function M.fodo (kf, kd)
      return sequence 'fodo' { l=10, refer='entry', beam=beam { particle='proton', energy=450 },
        quadrupole 'qf' { at=0, l=1, k1=kf }, quadrupole 'qd' { at=5, l=1, k1=kd } }
    end

    return M

It is loaded in a script by :literal:`require` with the name of the file without its extension:

.. code-block:: mad

    local twiss in MAD
    local fodo in require 'mymod'
    local tw = twiss { sequence=fodo(0.3, -0.28) }
    print(string.format("%.8f %.8f", tw.q1, tw.q2))       -- 0.25095791 0.21988593

The file is searched in the current directory, i.e. the directory where MAD is started and not the directory of the script, then in :file:`~/.mad`, then in the directory of the application, and in the other directories of :literal:`package.path`. A directory is added by:

.. code-block:: mad

    package.path = "/my/dir/?.mad;"..package.path

A module is executed once, the next :literal:`require` return the same value. Nothing is added to the environment, hence the names of the module cannot conflict with those of MAD.

Adding Components to MAD
------------------------

Components that should be found in the :literal:`MAD` environment as the native ones are added by :literal:`import`. The module returns a *table* whose keys are the new names in :literal:`MAD`, here a file :file:`mytools.mad`:

.. code-block:: mad

    -- file mytools.mad
    local M = {}
    M.twice = \x -> 2*x
    M.hello = \s -> "hello "..s
    return { mytools = M }

.. code-block:: mad

    local import in MAD
    import 'mytools'                                      -- MAD.mytools is defined
    print(MAD.mytools.twice(21), MAD.mytools.hello 'MAD') -- 42 hello MAD
    local twice in MAD.mytools                            -- use as the native modules

An error is raised, and nothing is added, if a name already exists with another value (see :literal:`import` in :doc:`MAD environment <mad_prg_mad>` for the details).

Adding a Module to the Sources
------------------------------

The modules of the application are the files :file:`src/madl_*.mad` of the source repository, loaded at startup by :file:`src/madl_main.mad` and embedded in the executable when it is built. Such a module returns a *table* as for :literal:`import`, its help is the file :file:`src/madh_*.mad` of the same name, and its tests are added to :file:`tests/utests`, see :doc:`Tests <mad_prg_tests>`.
