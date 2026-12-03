.. index::
   Utility functions

***********************
Miscellaneous Functions
***********************

This chapter describes the useful functions of the module :mod:`MAD.utility` that are complementary to the standard library for manipulating files, strings, tables, and more. The optional arguments are marked with a trailing underscore. The module also exports the functions :literal:`assert` and :literal:`error` of the standard library.

.. code-block:: lua

    local printf, strsplit, strsplitall, strbracket, strinter, tblcat, lst2str,
          bsearch, monotonic, str2cmp, rep in MAD.utility
    printf("%s %d\n", strsplit("mq.1, mb.2", ","))   -- mq.1 5
    local lst, n = strsplitall("a, 'b, c', d", ",")
    printf("%d %s\n", n, table.concat(lst, '|'))     -- 3 a|'b, c'|d
    print(strbracket "mq[3]")                         -- mq 3 5 1
    print(strinter("${name}: k1=${k1}", {name='qf', k1=0.3})) -- qf: k1=0.3
    print("${1} and ${2}" % {'x', 'y'})              -- x and y
    print(lst2str(tblcat({1,2}, {3})))               -- {1, 2, 3}
    print(bsearch({1,3,5,7}, 4), monotonic{1,2,2,3}) -- 3 1
    local t = { {x=1,y=2}, {x=1,y=1}, {x=0,y=5} }
    table.sort(t, str2cmp "x,-y")
    print(t[1].y, t[2].y, t[3].y)                    -- 5 2 1
    local r = rep(0.5, 3)
    print(#r, r[2], r[4])                            -- 3 0.5 nil

Files Functions
===============

.. function:: openfile (filename_, mode_, extension_)

   Return the file :var:`filename_` opened with the *string* :var:`mode_` (default: :literal:`"r"`). If the *string* (or *list* of strings) :var:`extension_` is given and :var:`filename_` does not end with it, the extension (or its first item) is appended. Without :var:`filename_`, it returns :literal:`io.stdin` or :literal:`io.stdout` depending on the mode, an integer :literal:`n` opens the file :literal:`"fort.n"`, and an open file (or :literal:`mockfile`, a file-like object whose methods do nothing, e.g. to discard an output) is returned as is. A missing file opened for reading returns :const:`nil`.

.. function:: fileexists (filename)

   Return :const:`true` if the file :var:`filename` exists, :const:`false` otherwise.

.. function:: fileisnewer (filename1, filename2, timeattr_)

   Return :const:`true` if the file :var:`filename1` is newer than the file :var:`filename2`, comparing their modification times, or the times given by the *string* :var:`timeattr_` (e.g. access or change times).

.. function:: filesplitname (filename)

   Return the path, the file name and the extension of the *string* :var:`filename`, e.g. :expr:`filesplitname "/a/b/c.tfs"` returns :literal:`"/a/b/"`, :literal:`"c.tfs"` and :literal:`"tfs"`.

.. object:: mockfile

   A file that does nothing, i.e. its methods :literal:`write`, :literal:`flush`, etc. can be called and discard their arguments.

Formatting Functions
====================

.. function:: printf (str, ...)

   Write :expr:`string.format(str, ...)` to :literal:`io.stdout`.

.. function:: fprintf (file, str, ...)

   Write :expr:`string.format(str, ...)` to :var:`file`, also available as the method :literal:`file:printf(str, ...)` of files.

.. function:: assertf (cond, str, ...)

   Raise an error with the message :expr:`string.format(str, ...)` if :var:`cond` is :const:`false` or :const:`nil`, otherwise return :var:`cond`.

.. function:: errorf (str, ...)

   Raise an error with the message :expr:`string.format(str, ...)`.

Strings Functions
=================

All the string parsers accept a starting index :var:`ini_` (default: :const:`1`).

.. function:: strinter (str, var, policy_)

   Return the *string* :var:`str` with the patterns :literal:`${key}` replaced by :expr:`tostring(var[key])`, also available as the operator :expr:`str % var`. The keys can be numbers, e.g. :literal:`${1}`, and can be nested, e.g. :literal:`${a${i}}`. The *string* :var:`policy_` specifies the behavior for the undefined keys: :literal:`'+'` raises an error (default), :literal:`'-'` removes the pattern, and :literal:`'='` keeps it, and it can also be given per key, e.g. :literal:`${key-}`. The pattern :literal:`${}` gives :literal:`$`.

.. function:: strtrim (str, ini_)

   Return the *string* :var:`str` without its leading and trailing spaces and its length.

.. function:: strnum (str, ini_)

   Return the *string* of the number at the start of :var:`str` (after spaces), its length and the index of the next character.

.. function:: strident (str, ini_)

   Return the identifier at the start of :var:`str` (after spaces), its length, the index of the next character and the index of the next character after the following spaces, e.g. :expr:`strident '  abc1 d'` returns :literal:`"abc1"`, :const:`4`, :const:`7`, :const:`8`.

.. function:: strquote (str, ini_)

   Return the *string* :var:`str` without its surrounding quotes :literal:`"` or :literal:`'` and with the escaped quotes unescaped, the index of the closing quote and the type of quotes (:const:`0` none, :const:`1` double quotes, :const:`2` single quotes). An unbalanced quote raises an error.

.. function:: strbracket (str, ini_)

   Split the *string* :literal:`"name[count]"` or :literal:`"name{count}"` and return the name, the count, the index of the closing bracket and the type of brackets (:const:`0` none, :const:`1` square brackets, :const:`2` curly brackets), e.g. :expr:`strbracket "mq{-2}"` returns :literal:`"mq"`, :const:`-2`, :const:`6`, :const:`2`. An unbalanced bracket raises an error.

.. function:: strsplit (str, seps, ini_)

   Return the trimmed part of :var:`str` before the first character found in the *string* :var:`seps`, the index of this character (:const:`0` if none) and the index of the separator in :var:`seps`.

.. function:: strqsplit (str, seps, ini_)

   Same as :func:`strsplit`, but ignoring the separators inside quoted strings.

.. function:: strsplitall (str, seps, ini_, r_)

   Return the *list* (or :var:`r_` filled) of all the trimmed parts of :var:`str` separated by the characters of :var:`seps`, ignoring the separators inside quoted strings, and their number.

Tables Functions
================

.. function:: kpairs (tbl, n_)

   Return an iterator over the keys of :var:`tbl` that are not indexes of its *list* part, i.e. its *set* part (:var:`n_` is the size of the list part, default :expr:`#tbl`).

.. function:: tblrep (val, n_, tbldst_)

   Return the *table* :var:`tbldst_` (default: :literal:`{}`) with its :var:`n_` first slots filled with :var:`val`.

.. function:: tblicpy (tblsrc, mtflag_, tbldst_)

   Return a shallow copy of the *list* part of :var:`tblsrc` in :var:`tbldst_` (default: :literal:`{}`), with its metatable if :var:`mtflag_` is :const:`true`.

.. function:: tblcpy (tblsrc, mtflag_, tbldst_)

   Return a shallow copy of the *table* :var:`tblsrc` in :var:`tbldst_` (default: :literal:`{}`), with its metatable if :var:`mtflag_` is :const:`true`.

.. function:: tbldeepcpy (tblsrc, mtflag_, xrefs_, tbldst_)

   Return a deep copy of the *table* :var:`tblsrc` in :var:`tbldst_` (default: :literal:`{}`), preserving the cross-references (recorded in :var:`xrefs_`), with the metatables if :var:`mtflag_` is :const:`true`.

.. function:: tblcat (tblsrc1, tblsrc2, mtflag_, tbldst_)

   Return the concatenation of the *lists* :var:`tblsrc1` and :var:`tblsrc2` in :var:`tbldst_` (default: :literal:`{}`).

.. function:: tblncat (...)

   Return the concatenation of the *lists* and of the values passed as arguments, e.g. :expr:`tblncat({1}, {2,3}, 4)` returns :literal:`{1, 2, 3, 4}`.

.. function:: tblkcat (tbl1, tbl2, mtflag_, tbldst_)

   Return the concatenation of the *tables* :var:`tbl1` and :var:`tbl2` in :var:`tbldst_` (default: :literal:`{}`), i.e. the *list* parts appended and the keys merged (those of :var:`tbl2` win). The metatable of :var:`tbl1` (or :var:`tbl2`) is set if :expr:`mtflag_ == true`.

.. function:: tblorder (tbl, key, n_)

   Return the *list* of tables :var:`tbl` (its :var:`n_` first items, default all) reordered in place by increasing values of their integer field :var:`key`, which must be unique (an error is raised otherwise).

.. function:: rep (x, n_)

   Return a read-only virtual *list* of :var:`n_` times the value :var:`x` (default: :math:`2^{30}`), useful for options per element.

.. function:: clearidxs (a, i_, j_)

   Return :var:`a` after removing its indexes :var:`i_` to :var:`j_` (default: all the *list* part).

.. function:: setidxs (a, k, i_, j_)

   Return :var:`a` after setting :expr:`a[i] = a[k[i-i_+1]]` for :literal:`i` from :var:`i_` to :var:`j_` (default: :const:`1` and :expr:`#a`), i.e. the indexes are filled with the values of the keys of the *list* :var:`k`.

.. function:: clearkeys (a, pred_)

   Return :var:`a` after removing its keys of the *set* part, or only the keys :literal:`k` such that :expr:`pred_(k)` is :const:`true`.

.. function:: setkeys (a, k_, i_, j_)

   Return :var:`a` after setting :expr:`a[k[i-i_+1]] = a[i]` for :literal:`i` from :var:`i_` to :var:`j_` (default: :const:`1` and :expr:`#a`), with the *list* of keys :var:`k_` (default: :var:`a` itself, i.e. each item becomes a key of itself, e.g. to build a set from a list). If :var:`k_` is a *number*, it is taken as :var:`i_`.

.. function:: countkeys (a)

   Return the number of keys of :var:`a`, including the indexes of the *list* part.

.. function:: keyscount (a, c_)

   Return the *table* :var:`c_` (default: :literal:`{}`) of the number of occurrences of each value of :var:`a`.

.. function:: val2keys (a)

   Return the *table* of the *lists* of the keys of each value of :var:`a`.

.. function:: lst2tbl (lst, tbl_)

   Return the *table* :var:`tbl_` (default: :literal:`{}`) with the items of the *list* :var:`lst` as keys set to :const:`true`.

.. function:: tbl2lst (tbl, lst_)

   Return the *list* :var:`lst_` (default: :literal:`{}`) of the keys of the *set* part of :var:`tbl`.

Searching Functions
===================

The searches accept the optional bounds :var:`low_` and :var:`high_` (default: :const:`1` and :expr:`#tbl`).

.. function:: bsearch (tbl, val, [cmp_,] low_, high_)

   Return by binary search in the *ordered list* :var:`tbl` the first index :literal:`i` such that :expr:`cmp(val, tbl[i])` is true, i.e. :literal:`high+1` if none. The comparison :var:`cmp_` can be a function or an operator string (e.g. :literal:`'<'`), and is :literal:`'<='` for ascending lists and :literal:`'>='` for descending lists by default. In the presence of multiple equal items, :literal:`"<="` (resp. :literal:`">="`) returns the index of the first equal item while :literal:`"<"` (resp. :literal:`">"`) returns the index next to the last equal item for ascending (resp. descending) order.

.. function:: lsearch (tbl, val, [cmp_,] low_, high_)

   Return by linear search in the *list* :var:`tbl` the first index :literal:`i` such that :expr:`cmp(val, tbl[i])` is true (default: :literal:`'=='`), or :literal:`high+1` if none.

.. function:: monotonic (tbl, [strict_,] [cmp_,] low_, high_)

   Return :const:`1` if the *list* :var:`tbl` is ascending, :const:`-1` if descending, :const:`0` if constant, or :const:`nil` if not monotonic, strictly if :var:`strict_` is :const:`true`.

Conversion Functions
====================

.. function:: log2num (log)

   Return :const:`1` for :const:`true` and :const:`0` for :const:`false` or :const:`nil`.

.. function:: num2log (num)

   Return :const:`true` for :const:`1` and :const:`false` for :const:`0`.

.. function:: num2str (num, fmt_)

   Return the *string* of the number :var:`num` formatted with :var:`fmt_` (default: :literal:`MAD.option.numfmt`), the sign of :const:`-0` being removed.

.. function:: int2str (int, fmt_)

   Return the *string* of the integer :var:`int` formatted with :var:`fmt_` (default: :literal:`MAD.option.intfmt`).

.. function:: str2str (str, fmt_)

   Return the *string* :var:`str` formatted with :var:`fmt_` (default: :literal:`MAD.option.strfmt`).

.. function:: str2cmp (str)

   Return the ordering function built from the compact ordering *string* :var:`str`, e.g. :literal:`"x,-y"` returns :expr:`\\a,b -> a.x < b.x or a.x == b.x and a.y > b.y`, for :literal:`table.sort` or the method :literal:`sort` of the mtables. A leading :literal:`-` reverses the order of the column.

.. function:: lst2str (lst, sep_)

   Return a readable *string* of the *list* :var:`lst`, e.g. :literal:`"{1, 2, 3}"`, with the separator :var:`sep_` (default: :literal:`", "`).

.. function:: tbl2str (tbl, sep_)

   Return a readable *string* of the *table* :var:`tbl`, including its *set* part, e.g. :literal:`'{1, ["x"]=2}'`.

.. function:: str2tbl (str, match_, ini_)

   Return the *list* of the matches of the pattern :var:`match_` in the *string* :var:`str` and their number.

Generic Functions
=================

.. function:: same (a, ...)

   Return an object similar to :var:`a`, i.e. of the same type and size but not initialized, using its method :literal:`same` if it exists, an empty table with the same metatable for a *table*, and :var:`a` itself for a value.

.. function:: copy (a, ...)

   Return a copy of :var:`a`, using its method :literal:`copy` if it exists, and :var:`a` itself for a value.

The following generic functions are in the :literal:`MAD` environment (not in :mod:`MAD.utility`):

.. function:: tostring (a, ...)

   Return a *string* of :var:`a`, extending the function :literal:`tostring` of Lua to the MAD objects, to the *mappables* (using :func:`tbl2str`) and to the *iterables* (using :func:`lst2str`); a *string* is returned as is. To use it in :literal:`print`, export it to the global environment with :expr:`MAD.export('tostring', true)`.

.. function:: totable (a, ...)

   Return a *table* built from :var:`a`: a *table* is returned as is, a value is put in a *list*, an object with the method :literal:`totable` uses it, and an *iterable* is converted by iteration.

.. function:: toboolean (a)

   Return :const:`true` for :const:`true` and :literal:`'true'`, :const:`false` for :const:`false` and :literal:`'false'`, and :const:`nil` otherwise.

Special Functions
=================

.. function:: pause (msg_, val_)

   Display the *string* :var:`msg_` and wait for the return key, or exit if the typed text is the *string* :var:`val_`, or sleep :var:`val_` milliseconds if it is a *number*.

.. function:: luatostring (a)

   The original function :literal:`tostring` of Lua, in :mod:`MAD.utility`.

.. function:: timeit (fun, msg_, file_)

   Call the function :var:`fun`, print its CPU time with the message :var:`msg_` to :var:`file_` (default: :literal:`io.stdout`), e.g. :literal:`"timing msg: 0.00 s"`, and return its results.

.. function:: atexit (fun, uniq_)

   Register the function :var:`fun` to be called at the exit of MAD, in the reverse order of the registrations, only once if :var:`uniq_` is :const:`true`.

.. function:: runonce (fun, ...)

   Call the function :var:`fun` with the arguments only the first time.

.. function:: collectlocal (fun_, env_)

   Return the *table* :var:`env_` (default: :literal:`{}`) filled with the local variables active in the caller, or at the call level :var:`fun_` if it is a *number* (:const:`1` is the caller). A function :var:`fun_` collects nothing, as only the names of its parameters are visible, without values. Note that a tail call :expr:`return collectlocal()` collects the locals of the caller of the caller.
