.. _ch.prg.cmd:

Commands
========

The commands (e.g. :var:`survey`, :var:`track`, :var:`twiss`, :var:`match`) are objects created from the root object :literal:`command` of the :literal:`MAD` environment. A command is an object whose instantiation executes it and returns the results of its :literal:`exec` function instead of the new instance. The function :literal:`is_command` of the :doc:`typeid <mad_mod_types>` module identifies the commands.

Adding Commands
---------------

A new command is created from :literal:`command` with its default attributes and the attribute :literal:`exec`, the *function* executed when a child is created, called with the new instance as argument. The reference commands of MAD are read-only, and new commands should be made read-only too to protect their default attributes:

.. code-block:: mad

    local command in MAD
    local hello = command 'hello' {
      who='world',                                  -- default attribute
      exec=\s -> 'hello '..s.who,                   -- executed on instantiation
    } :set_readonly()
    print(hello { who='MAD' })                      -- hello MAD
    local cmd = hello { who='NG', exec=false }      -- instance not executed
    print(cmd.who, cmd { })                         -- NG hello NG

The rules of the commands are:

- :literal:`exec=func` defines (or overrides) the function executed by the children, called with the new instance as argument, and its results are returned by the instantiation.
- :literal:`exec=false` creates the instance without executing it, its children are executed. This is used to prepare a command with a set of attributes, e.g. :expr:`track { exec=false } :copy_variables(self) { ... }` inside another command, see the method :literal:`copy_variables` of the :doc:`objects <mad_gen_object>`.
- The attributes of a command are inherited and can be set in the parent, e.g. a user command derived from :var:`twiss` with other default attributes.
- Executing a command without :literal:`exec` definition raises an error.

The attribute :literal:`__attr` of the reference commands lists their attributes, used by :literal:`copy_variables` to transfer the setup of a command to another command.
