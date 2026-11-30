External modules
================
.. _ch.mod.extrn:

This chapter describes the external modules embedded in MAD-NG and available from the module :mod:`MAD` (functional programming, regular expressions, JSON, CSV, file system, strict mode, unit tests, reflection of C types and debugger), and the profiler of LuaJIT. Each module is retrieved from :mod:`MAD`, e.g. :expr:`local lfun, json in MAD`, except the profiler, which is loaded by :literal:`require` (see below), and keeps the semantic of its original library, whose documentation is referenced.

Functional programming (lfun)
-----------------------------

.. code-block:: mad

    local lfun in MAD
    local range, map, filter, reduce, sum, totable, iter in lfun
    lfun.iter(gen):map(f):filter(p):reduce(f, init)   -- chaining

The module lfun is the library Lua Fun (R. Tsisyk) of high-performance
functional programming, see https://luafun.github.io, extended
to MAD iterable and lengthable objects (e.g. vectors, ranges). It provides
generators (range, duplicate, tabulate, zeros, ones, rands), slicing (nth,
head, tail, take, drop), indexing, filtering (filter, grep, partition),
reducing (foldl, reduce, length, totable, sum, product, min, max, all,
any), transformations (map, enumerate, intersperse), compositions (zip,
cycle, chain) and operators.

The complete list of the functions of lfun, with their aliases in parentheses, is:

- iterators: :literal:`iter`, :literal:`wrap`, :literal:`each` (:literal:`for_each`, :literal:`foreach`);
- generators: :literal:`range`, :literal:`duplicate` (:literal:`xrepeat`, :literal:`replicate`), :literal:`tabulate`, :literal:`zeros`, :literal:`ones`, :literal:`rands`;
- slicing: :literal:`nth`, :literal:`head` (:literal:`car`), :literal:`tail` (:literal:`cdr`), :literal:`take_n`, :literal:`take_while`, :literal:`take`, :literal:`drop_n`, :literal:`drop_while`, :literal:`drop`, :literal:`span` (:literal:`split`, :literal:`split_at`);
- indexing: :literal:`index` (:literal:`index_of`, :literal:`elem_index`), :literal:`indexes` (:literal:`indices`, :literal:`elem_indexes`, :literal:`elem_indices`);
- filtering: :literal:`filter` (:literal:`remove_if`), :literal:`grep`, :literal:`partition`;
- reducing: :literal:`foldl` (:literal:`reduce`), :literal:`length`, :literal:`totable`, :literal:`tomap`, :literal:`is_prefix_of`, :literal:`is_null`, :literal:`all` (:literal:`every`), :literal:`any` (:literal:`some`), :literal:`sum`, :literal:`product`, :literal:`min` (:literal:`minimum`), :literal:`min_by` (:literal:`minimum_by`), :literal:`max` (:literal:`maximum`), :literal:`max_by` (:literal:`maximum_by`);
- transformations: :literal:`map`, :literal:`enumerate`, :literal:`intersperse`;
- compositions: :literal:`zip`, :literal:`cycle`, :literal:`chain`;
- operators: :literal:`operator` (:literal:`op`), the table of the operators as functions.

Their semantic is the one of Lua Fun, see its documentation.

Example:

.. code-block:: mad

    local lfun in MAD
    local range, map, filter, sum, totable in lfun
    print(sum(map(\x -> x^2, range(4))))                        -- 30
    local even = totable(filter(\x -> x%2 == 0, range(10)))
    print(table.concat(even, ' '))                              -- 2 4 6 8 10
    local s = lfun.iter{1,2,3}:map(\x -> 2*x):reduce(\a,x -> a+x, 0)
    print(s)                                                    -- 12

Regular expressions (regex)
---------------------------

.. code-block:: mad

    local regex in MAD
    regex.match(str, pat [, init])      -- captures or position after the match
    regex.find(str, pat [, init])       -- start and end of the first match
    regex.gsub(str, pat, rep)           -- substitution of all matches
    local p = regex.compile(pat [, defs]) -- compiled pattern, p:match(str)

The module regex is the module re of LPeg (R. Ierusalimschy), i.e. regular
expressions with the syntax of the Parsing Expression Grammars, see
http://www.inf.puc-rio.br/~roberto/lpeg/re.html. Captures are given by {},
classes by [...] and %a, %d, %l, %s, %w, etc. The function
regex.updatelocale() updates the predefined classes to the current locale.

Example:

.. code-block:: mad

    local regex in MAD
    print(regex.match("x = 12.5", "{[%a]+} %s* '=' %s* {[%d.]+}")) -- x 12.5
    print(regex.find("mq.12r1.b1", "[%d]+"))                         -- 4 5
    print(regex.gsub("mb.a8r1", "[%d]", "#"))                        -- mb.a#r#
    local name = regex.compile "{[%l]+} '.' {[%w]+}"
    print(name:match "mq.a12")                                       -- mq a12

JSON (json)
-----------

.. code-block:: mad

    local json in MAD
    local str = json.encode(val)        -- Lua value to JSON string
    local val = json.decode(str)        -- JSON string to Lua value
    json.write(filename, val), json.read(filename), json.print(val)

The module json is the library json.lua (rxi), see
https://github.com/rxi/json.lua, extended with the functions write, read and
print for files. Tables with consecutive integer keys starting at 1 are
arrays; an empty table is encoded as []. Other tables must have string keys
and are encoded as objects. Mixed keys and sparse arrays are not supported.

JSON null is decoded as Lua nil: object entries containing null disappear,
and null inside an array leaves a hole. Such arrays cannot in general be
encoded again without replacing their nil entries.

write and read accept a filename or an open file. Files opened by these
functions are closed; supplied files remain open. A nil filename selects
standard output for write or standard input for read. print writes to
standard output. write encodes the value before opening the destination,
preserving an existing file if the value cannot be encoded.

encode returns a string, decode and read return the decoded Lua value.
write and print return no value.

decode triggers an error for invalid JSON strings, encode for unsupported
values (e.g. functions, sparse arrays, nan).

Example:

.. code-block:: mad

    local json in MAD
    local s = json.encode { name='qf', k1=0.3, at={1, 2} }
    local t = json.decode(s)
    print(t.name, t.k1, t.at[2])          -- qf 0.3 2
    print(json.encode { 1, 2, 3 })        -- [1,2,3]

CSV (csv)
---------

.. code-block:: mad

    local csv in MAD
    local rows, hdr = csv.decode(str [, opt])  -- CSV string to rows and header
    local str = csv.encode(rows [, opt])       -- rows to CSV string
    csv.write(filename, rows [, opt]), csv.read(filename [, opt]), csv.print(rows [, opt])

The module csv reads and writes comma separated values (RFC 4180), the format of spreadsheets, pandas and the csv module of Python. It is based on the library ftcsv 1.5.0, see https://github.com/FourierTransformer/ftcsv, made strict and extended with the functions write, read and print for files, as the module json. The options rename, fieldsToKeep, headerFunc, ignoreQuotes and parseLine of ftcsv are not available.

Records end with LF, CRLF or CR, and a UTF-8 BOM at the start is skipped. Fields containing the separator, a quote or a line break are enclosed in double quotes, and a quote inside them is doubled (:literal:`""`). Spaces are part of the fields. Empty lines are skipped, as in Python, and a record made of one empty field is written :literal:`""`. CSV has no types: the fields are strings unless the option :literal:`number` is set.

decode and read return the rows as tables indexed by the names of the first record (the header), and the list of these names. With :literal:`header=false`, they return the records as arrays of fields.

encode, write and print take rows as arrays of fields or as tables indexed by names. The header is :literal:`opt.header` (list of names, which sets the column order) or, for indexed rows, the sorted names of the first row; it is written as the first record. Finite numbers never lose digits: they are written with :literal:`%.17g`, or with the fewest digits that read back the same double with :literal:`short=true`. nan, inf and -inf are written :literal:`nan`, :literal:`inf` and :literal:`-inf`, which Python and pandas read. Booleans are written :literal:`true` and :literal:`false`, and nil is an empty field.

Options of decode and read:

- :literal:`sep`: separator, one character, default :literal:`','` (e.g. :literal:`';'`, :literal:`'\t'`).
- :literal:`header`: :literal:`false` returns the records as arrays, default :literal:`true`.
- :literal:`number`: :literal:`true` converts the unquoted fields that are numbers, i.e. :literal:`[+-](d+[.d*]|.d+)[(e|E)[+-]d+]`, nan, inf or infinity in any case; quoted fields remain strings. Default :literal:`false`.
- :literal:`empty`: value of the empty unquoted fields, default :literal:`""` (e.g. :literal:`0/0`, as pandas).

Options of encode, write and print:

- :literal:`sep`: separator, default :literal:`','`.
- :literal:`header`: list of names, see above.
- :literal:`quote`: :literal:`"minimal"` (default) quotes the fields that need it, :literal:`"strings"` quotes all fields but numbers (read back with :literal:`number=true`, the types are kept), :literal:`"all"` quotes all fields, as QUOTE_MINIMAL, QUOTE_NONNUMERIC and QUOTE_ALL of Python.
- :literal:`short`: :literal:`true` writes the numbers with the fewest digits that read back the same double (slower), default :literal:`false`.
- :literal:`eol`: end of records, default :literal:`"\n"` (:literal:`"\r\n"` for RFC 4180 strictly).

write and read accept a filename or an open file. Files opened by these functions are closed; supplied files remain open. A nil filename selects standard output for write or standard input for read. print writes to standard output. write encodes the rows before opening the destination, preserving an existing file if the rows cannot be encoded.

decode triggers an error with the line number for invalid CSV: a quote inside an unquoted field or a record with another number of fields than the first (both accepted by Python), a character after a closing quote, an unterminated quoted field, an empty or duplicated name in the header. encode triggers an error for unsupported values (tables, functions, ...), a key of a row not in the header (as Python DictWriter), or a row with more fields than the header.

Example:

.. code-block:: mad

    local csv in MAD
    local rows, hdr = csv.decode('name,k1,note\nqf,0.3,"focusing, f1"\nqd,-0.3,\n',
                                 {number=true})
    print(#rows, hdr[2], rows[1].note, rows[2].k1)    -- 2 k1 focusing, f1 -0.3
    io.write(csv.encode({ {name='qf', k1=0.3} }, {header={'name','k1'}, short=true}))
    -- name,k1
    -- qf,0.3
    io.write(csv.encode{ {'a', 'b "c"'}, {1, 0/0} })
    -- a,"b ""c"""
    -- 1,nan
    print(pcall(csv.decode, 'a,b\n1,2,3\n'))
    -- false csv: record 2 has 3 fields, 2 expected (line 2)

File system (filesys)
---------------------

.. code-block:: mad

    local filesys in MAD
    filesys.currentdir(), filesys.chdir(path), filesys.mkdir(path)
    filesys.rmdir(path), filesys.dir(path), filesys.attributes(path [, name])

The module filesys is the library LuaFileSystem (lfs), see
https://keplerproject.github.io/luafilesystem/manual.html. It provides the
directory functions currentdir, chdir, mkdir, rmdir, dir (iterator), the
file attributes attributes, symlinkattributes, touch, link, and lock, unlock,
lock_dir (lock file of a directory), setmode.

Example:

.. code-block:: mad

    local filesys in MAD
    local dir = filesys.currentdir()      -- current directory
    print(filesys.attributes('.', 'mode')) -- directory
    filesys.mkdir('tmp_lfs')              -- create a directory
    for f in filesys.dir('tmp_lfs') do io.write(f, ' ') end print() -- . ..
    print(filesys.rmdir('tmp_lfs'))       -- true

Strict mode (strict)
--------------------

.. code-block:: mad

    local strict in MAD
    strict(true|extra)                  -- enable (extra: names allowed to write)
    strict(false)                       -- disable
    local mode = strict 'status'        -- current mode (true or false)

The function strict sets a metatable on the global environment _G that warns
for the reading of undeclared global variables and for the writing of new
global variables (except the names in the table extra), as discussed in
http://www.lua.org/pil/14.2.html. MAD runs the scripts in strict mode. The
function returns the previous mode (a boolean).

strict triggers an error if _G has a metatable not set by strict.

Example:

.. code-block:: mad

    local strict in MAD
    print(strict'status')                 -- true (MAD scripts run in strict mode)
    strict(false)                         -- disable the checks
    undeclared = 1                        -- no warning
    strict(true)                          -- enable the checks again
    print(strict'status', undeclared)     -- true 1

Unit tests (utest)
------------------

.. code-block:: mad

    local utest in MAD
    local assertEquals, assertAlmostEquals, assertTrue, ... in utest
    utest.LuaUnit.run(...)              -- run the global Test* tables

The module utest is the library LuaUnit 3.4 (P. Fremy), see
http://luaunit.readthedocs.io/en/latest/. Test suites are tables named Test\*
with methods test\* (setUp and tearDown are optional), run by
LuaUnit.run(options) for the global tables (e.g. -o text, -p pattern,
-v verbose), or by runSuiteByInstances for explicit tables. The unit tests
of MAD use utest (tests/utests). The module provides LuaUnit and its
assertions, e.g. assertEquals, assertAlmostEquals, assertTrue, assertFalse,
assertNil, assertError, assertErrorMsgContains, assertStrContains.

Example:

.. code-block:: mad

    local utest in MAD
    local assertEquals, assertAlmostEquals, assertTrue in utest
    local TestDemo = {}
    function TestDemo:testSum ()
      assertEquals(1+1, 2)
      assertAlmostEquals(0.1+0.2, 0.3, 1e-15)
      assertTrue(#'MAD' == 3)
    end
    local lu = utest.LuaUnit.new()
    lu:setOutputType('text')
    lu:runSuiteByInstances { {'TestDemo', TestDemo} } -- 1 success, 0 failures

Reflection (reflect)
--------------------

.. code-block:: mad

    local reflect in MAD
    local rt = reflect.typeof(ctype|cdata)   -- reflected type
    rt.what, rt.name, rt.size, rt:members()  -- kind, name, size, members

The module reflect is the LuaJIT FFI reflection library of P. Cawley, see
https://corsix.github.io/ffi-reflect/. It describes the C types: what (kind,
e.g. 'int', 'struct', 'array', 'ptr', 'func'), name, size, alignment,
element_type, and iterators members, arguments, values.
reflect.getmetatable(ctype) returns the metatable associated to the C type.

Example:

.. code-block:: mad

    local reflect in MAD
    ffi.cdef "typedef struct { int n; double v[4]; } myvec_t;"
    local rt = reflect.typeof(ffi.typeof('myvec_t'))
    for m in rt:members() do print(m.name, m.type.what, m.offset) end
                                          -- n int 0
                                          -- v array 8
    print(reflect.typeof(ffi.new('double[3]')).size) -- 24

Debugger (dbg)
--------------

.. code-block:: mad

    local dbg in MAD
    dbg()                               -- break into the debugger here
    dbg.call(f, ...)                    -- call f and break on error
    dbg.pp(value [, depth])             -- pretty print a value
    dbg.dbgfun(name [, env])            -- break when the function name is called
    dbg.dbghook([mode [, count]])       -- trace the calls and returns

The module dbg is the debugger debugger.lua (S. Lembcke), see
https://github.com/slembcke/debugger.lua. At the prompt, the commands are
c(ontinue), s(tep), n(ext), f(inish), u(p), d(own), i(nspect) [index],
w(here) [count], e(val) [statement], p(rint) [expression], t(race),
l(ocals), h(elp) and q(uit). dbg.error and dbg.assert break before raising
the error. dbg.dbghook(mode, count) prints the events of the debug hook
(source:line, call or return, function name and definition) with mode 'c'
(calls), 'r' (returns), 'l' (lines) or a combination (default 'cr'),
count the instruction count, and dbghook('off') stops the trace. The
profiler is described below.

The behavior of the debugger can be tuned with dbg.auto_where (number of
source lines displayed at each stop, default false, i.e. none),
dbg.auto_eval (evaluate the commands that are not recognized, default
false), dbg.pretty_depth (depth of the pretty printing, default 3) and
dbg.use_color(true|false) (colored output), and
dbg.msgh is a message handler for xpcall that breaks into the debugger.
dbg.exit(code) exits from the application, dbg.write and dbg.writeln write
to the debugger output.

Example:

.. code-block:: mad

    local dbg in MAD
    dbg.pp { a=1 }                        -- pretty print: {"a" = 1}
    print(dbg.pretty({1, {2}}, 1))        -- {1 = 1, 2 = table: 0x...}

Profiler (ljit_p, ljit_zone)
----------------------------

.. code-block:: mad

    mad -jp[=mode[,file]] script.mad      -- profile the whole script
    local prof = require 'ljit_p'           -- profile a part of a script
    prof.start([mode [, file]]) ... prof.stop()
    local zone = require 'ljit_zone'        -- named zones of the profile
    zone 'name' ... zone()
    mad -jv[=file] script.mad              -- verbose JIT compiler (traces)
    mad -jdump[=mode[,file]] script.mad    -- dump the traces (IR, machine code)

The profiler of LuaJIT samples the running code and reports where the time
is spent (percentages), with a low overhead. The report is printed at the
end (or at prof.stop()) on the terminal, or in file (also the environment
variable LUAJIT_PROFILEFILE). The mode is a string of options:

::

      f  stack dump: function name, otherwise module:line (default),
      F  idem, always prepend the module,
      l  stack dump: module:line,
      n  stack dump depth (callee < caller, default 1), -n inverse depth,
      s  split the stack dump after the first level,
      p  full path of the module names,
      v  VM states (e.g. interpreted, compiled, C, garbage collector),
      z  zones (see below),
      r  raw sample counts instead of percentages,
      a  annotate excerpts of the source files, A complete source files,
      G  raw output for graphical tools (e.g. flame graphs),
      m<n> minimum sample percentage shown (default 3),
      i<n> sampling interval in milliseconds (default 10).

e.g. mad -jp=vl2 script.mad shows the VM states with module:line on two
levels of the stack. The zone module pushes (zone 'name') and pops
(zone()) named zones; zone:get() returns the current one, shown with mode z.
The option -jv prints the traces compiled or aborted by the JIT compiler, useful
to find the code that stays interpreted (e.g. NYI functions). The option -jdump
prints the traces with their bytecode, IR and machine code (e.g. -jdump=im: IR
and machine code), disassembled by ljit_dis_x86, ljit_dis_x64 or ljit_dis_arm64
(native build of Apple silicon).

Example:

.. code-block:: mad

    local prof = require 'ljit_p'
    prof.start 'f'                         -- function names
    local s = 0
    for i=1,1e7 do s = s + math.sin(i) end
    prof.stop()                            -- e.g. 100%  script.mad:0

