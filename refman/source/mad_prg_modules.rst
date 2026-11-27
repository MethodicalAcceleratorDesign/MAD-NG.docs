.. _ch.prg.mod:

Modules
=======

A module is a file of Lua or MAD code returning a *table* of the components it provides, e.g. functions, objects or commands, loaded with :literal:`require` or imported into the :literal:`MAD` environment with :literal:`import`, see :doc:`MAD environment <mad_prg_mad>`.

Adding Modules
--------------

A user module is a script, e.g. :file:`mymod.mad`, returning a *table* of named components, here the *table* :literal:`mymod`:

.. code-block:: mad

    -- file mymod.mad
    local M = {}
    M.twice = \x -> 2*x
    M.hello = \s -> "hello "..s
    return { mymod = M }

It is loaded from a script in the same directory (or in the path of :literal:`package.path`) with :literal:`require`, or with :literal:`import`, which loads the module and adds each pair (*key*, *value*) of the returned *table* to the :literal:`MAD` environment (an error is raised if a key already exists with another value, unless :literal:`override` is :const:`true`, and a module already imported is not imported again):

.. code-block:: mad

    local import in MAD
    import 'mymod'                                  -- MAD.mymod is now defined
    print(MAD.mymod.twice(21), MAD.mymod.hello('MAD')) -- 42 hello MAD
    local m = require 'mymod'                       -- the same table
    print(m.mymod == MAD.mymod)                     -- true
    import 'mymod'                                  -- already imported: nothing done

The function :literal:`import` looks for the module :literal:`madl_name` first, then :literal:`name`. The components of the modules should be retrieved in local variables with the :literal:`local ... in` syntax for speed and readability, e.g. :expr:`local twice in MAD.mymod`.

Embedding Modules
-----------------

The modules of the MAD-NG application are the files :file:`src/madl_*.mad` (and :file:`*.lua`) of the source repository, loaded by :file:`src/madl_main.mad` at startup and embedded in the executable when it is built. A module embedded in the application follows the same rules as a user module: it returns a *table* of components that are imported in the :literal:`MAD` environment, and it can extend the :doc:`typeid <mad_mod_types>` module with the identification functions of its new types.
