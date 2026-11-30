Introduction
============
.. _ch.gen.intro:

Presentation
------------

The Methodical Accelerator Design -- Next Generation application is an all-in-one standalone versatile tool for particle accelerator design, modeling, and optimization, and for beam dynamics and optics studies. Its general purpose scripting language is based on the simple yet powerful Lua programming language (with a few extensions) and embeds the state-of-the-art Just-In-Time compiler LuaJIT. Its physics is based on symplectic integration of differential maps made out of GTPSA (Generalized Truncated Power Series Algebra). The physics of the transport maps and the normal form analysis were both strongly inspired by the PTC/FPP library from E. Forest. MAD-NG development started in 2016 by the author as a side project of MAD-X, hence MAD-X users should quickly become familiar with its ecosystem, e.g. lattice definitions.

MAD-NG is free open-source software, distributed under the GNU General Public License v3.\ [#f1]_ The source code, unit tests\ [#f5]_, integration tests, and examples are all available on its Github `repository <https://github.com/MethodicalAcceleratorDesign/MAD>`_, including the `documentation <https://github.com/MethodicalAcceleratorDesign/MADdocs>`_ and its LaTeX source. For convenience, the binaries and few examples are also made available from the `releases repository <http://cern.ch/mad/releases/madng/>`_ located on the AFS shared file system at CERN.

Installation
------------

Download the binary corresponding to your platform from the `releases repository`_ and install it in a local directory. Update (or check) that the :literal:`PATH` environment variable contains the path to your local directory or prefix :literal:`mad` with this path to run it. Rename the application from :literal:`mad-arch-v.m.n` to :literal:`mad` and make it executable with the command ':literal:`chmod u+x mad`' on Unix systems or add the :literal:`.exe` extension on Windows.

To build MAD-NG from the sources of the repository, run :literal:`make -f Makefile.arch` in the directory :literal:`src` with the makefile of the platform, which links the external libraries of the directory :literal:`bin/arch`: :literal:`Makefile.linux` (:literal:`bin/linux`, and :literal:`Makefile.lxplus` for a portable build without :literal:`-flto` nor :literal:`-march=native`), :literal:`Makefile.macos` for the native build of Apple silicon (arm64, :literal:`bin/macos`), the default build on macOS, :literal:`Makefile.macosi` for the Intel build (x86_64, :literal:`bin/macosi`), which also runs on Apple silicon through Rosetta, and :literal:`Makefile.windows` (:literal:`bin/windows`). The release 1.2 is the last one delivered with an Intel binary for macOS, the next ones provide the native arm64 binary, the Intel build being made on demand. The libraries of :literal:`bin/arch` must be built first with the recipes of :literal:`lib/README.*` when they are missing or older than the sources of :literal:`lib`, e.g. after an update of LuaJIT. The makefiles call the compilers :literal:`gcc`, :literal:`g++` and :literal:`gfortran` found in the :literal:`PATH`, which must be those of the target architecture, e.g. on Apple silicon the GCC of Homebrew in :literal:`/opt/homebrew` (target :literal:`aarch64-apple-darwin`) for :literal:`Makefile.macos` and an Intel GCC (target :literal:`x86_64-apple-darwin`) for :literal:`Makefile.macosi`; :literal:`gcc -dumpmachine` prints the target. The options :literal:`-mcpu=native` (arm64) and :literal:`-march=native` (x86_64) optimize the code for the processor of the machine that builds it, hence the binary may not run on an older processor (use :literal:`Makefile.lxplus` on Linux for a portable binary). The makefiles embed the Lua modules and the help files in the executable, which is then standalone; the modules listed in the variable :literal:`NOT` of the makefile, e.g. :literal:`NOT := $(wildcard *.mad help/*.mad)` for the development, are not embedded and are searched at run time in the current directory, then in :literal:`~/.mad` and in the directory of the executable (or the paths of :literal:`MAD_PATH`), i.e. their changes are seen without rebuilding, and a copy of a module left in the current directory replaces it. The external libraries are LuaJIT, LAPACK, FFTW3, NFFT3, NLopt, LPeg and LFS.

.. code-block:: console
	
	$ ./mad -h
	usage: ./mad [options]... [script [args]...].
	Available options are:
	  -e chunk  Execute string 'chunk'.
	  -i        Enter interactive mode.
	  -q        Do not display MAD header.
	  -l name   Require library 'name'.
	  -b ...    Save or list bytecode.
	  -j cmd    Perform JIT control command.
	  -O[opt]   Control JIT optimizations.
	  -E        Ignore environment variables.
	  --        Stop handling options.
	  -         Execute stdin and stop handling options.

The option :literal:`-h` lists the options of LuaJIT, and the option :literal:`-hh` lists also the options added by MAD, :literal:`-M` (do not load the MAD environment), :literal:`-Mt[=n]` (set the trace level to :literal:`n`, default :const:`1`) and :literal:`-MT[=n]` (idem with the location of the traces), see :doc:`MAD environment <mad_prg_mad>`.

Releases version
""""""""""""""""

MAD-NG releases are tagged on the Github repository and use mangled binary names on the releases repository, i.e. :literal:`mad-arch-v.m.n` where:

:arch: is the platform architecture for binaries among :literal:`linux`, :literal:`macos` and :literal:`windows`.
:v: is the **v**\ ersion number, :const:`0` meaning beta-version under active development.
:m: is the **m**\ ajor release number corresponding to features completeness.
:n: is the mi\ **n**\ or release number corresponding to bug fixes.


Interactive Mode
----------------

To run MAD-NG in interactive mode, just type its name at the shell prompt like any command-line tool. It is recommended to wrap MAD-NG with the `readline wrapper <http://github.com/hanslub42/rlwrap>`_ :literal:`rlwrap` in interactive mode for easier use and commands history:

.. code-block:: console

  $ rlwrap ./mad
     ____  __   ______    ______     |   Methodical Accelerator Design
      /  \/  \   /  _  \   /  _  \   |   release: 1.2.0 (OSX 64)
     /  __   /  /  /_/ /  /  /_/ /   |   support: MAD-NG on GitHub
    /__/  /_/  /__/ /_/  /_____ /    |   licence: GNU GPL v3 (C) 2016+
                                     |   started: 2026-11-16 10:43:36
  > print "hello world!"
  hello world!

Here the application is assumed to be installed in the current directory '`.`' and the character ':literal:`>`' is the prompt waiting for user input in interactive mode. If you write an incomplete statement, the interpreter waits for its completion by issuing a different prompt:

.. code-block::
	
	> print                -- 1st level prompt, incomplete statement
	>> "hello world!"      -- 2nd level prompt, complete the statement
	hello world!           -- execute

Typing the character ':literal:`=`' right after the 1st level prompt is equivalent to call the :literal:`print` function:

.. code-block::
	
	> = "hello world!"     -- 1st level prompt followed by =
	hello world!           -- execute print "hello world!"
	> = MAD.option.numfmt
	% -.10g


To quit the application type :literal:`Ctrl+D` to send :literal:`EOF` (end-of-file) on the input, [#f2]_ or :literal:`Ctrl+\\` to send the :literal:`SIGQUIT` (quit) signal. The :literal:`Ctrl+C` key sends the :literal:`SIGINT` (interrupt) signal, which interrupts the running statement with an error and returns to the prompt. A loop compiled by the JIT may ignore the first :literal:`Ctrl+C`, then a second one interrupts it:

.. code-block::

	> while true do end    -- loop forever, 1st Ctrl+C doesn't stop it
	stdin:1: interrupted!  -- 2nd Ctrl+C, statement interrupted
	stack traceback:
		stdin:1: in main chunk
		[C]: at 0x0100055af0
	>                      -- back to the prompt

	> while true do end    -- loop forever, a single Ctrl+\ does stop it
	Quit: 3                -- Signal 3 caught, application stopped


In interactive mode, each line input is run in its own *chunk*\ [#f3]_, which also rules variables scopes. Hence :literal:`local` variables are not visible between chunks, i.e. input lines. The simple solutions are either to use global variables or to enclose local statements into the same chunk delimited by the :literal:`do ... end` keywords:

.. code-block::
	
	> local a = "hello"
	> print(a.." world!")
	  stdin:1: attempt to concatenate global 'a' (a nil value)
	  stack traceback:
	  stdin:1: in main chunk
	  [C]: at 0x01000325c0
	
	> do                   -- 1st level prompt, open the chunk
	>> local a = "hello"   -- 2nd level prompt, waiting for statement completion
	>> print(a.." world!") -- same chunk, local 'a' is visible
	>> end                 -- close and execute the chunk
	hello world!
	> print(a)             -- here 'a' is an unset global variable
	nil
	> a = "hello"          -- set global 'a'
	> print(a.." world!")  -- works but pollutes the global environment
	hello world!


Batch Mode
----------

To run MAD-NG in batch mode, just run it in the shell with a script file as argument on the command line, optionally followed by arguments passed to the script in the global *table* :literal:`arg` (:literal:`arg[0]` is the script name, :literal:`arg[1]` the first argument, etc.):

.. code-block:: console
	
	$ ./mad [mad options] myscript.mad [args...]


where the script contains programs written in the MAD-NG programming language (see :doc:`Scripting <mad_gen_script>`).

Online Help
-----------

MAD-NG is equipped with an online help system\ [#f4]_ useful in interactive mode to quickly search for information displayed in the :literal:`man`-like Unix format. :literal:`help()` lists the main topics, :literal:`help 'topic'` displays a page and the list of its subtopics, :literal:`help 'topic subtopic'` a subtopic, and a name that is not a topic is searched as a pattern. In interactive mode, the help prompts for the subtopics to navigate (as gnuplot):

.. code-block:: console

	> help()
	Topics (help 'topic' or help 'topic subtopic'):
	  MAD, MADX, aper_n1, aperture, beam, beta0, bline, cdamap, checkglobal,
	  cmatrix, cofind, command, complex, constant, correct, csv, ctpsa, cvector,
	  cvname, damap, dbg, dynmap, element, env, errors, export, filesys, geomap,
	  gfunc, gmath, gphys, gplot, gtpsad, guide, gutil, help, imatrix, import,
	  ivector, json, lfun, linspace, logrange, logspace, match, matrix, monomial,
	  mtable, nlogrange, normal, nrange, object, option, plot, profiler, pymad,
	  range, reflect, regex, rkint, sequence, show, strict, survey, symint, synrad,
	  taper, toboolean, tocomplex, torange, tostring, totable, tpsa, trace, track,
	  twiss, typeid, utest, utility, vector, warn.

	> help 'twiss chrom'                -- subtopic chrom of twiss
	> help 'rdt'                        -- topics containing rdt

The topic :literal:`help 'guide'` shows a complete workflow (see also the chapter :doc:`Guide <mad_gen_guide>`), and :literal:`help('**', 'madng-help.txt')` writes the whole help into a file as numbered sections (main topics and their subtopics), e.g. to read it at once or to give it to another program.

Complementary to the :literal:`help` function, the function :literal:`show` displays the type and value of variables, and if they have attributes, the list of their names in the lexicographic order:

.. code-block:: console
	
	> show "hello world!"
	:string: hello world!
	> show(MAD.option)
	:MAD.option
	colwidth           :number: 18
	dontstab           :boolean: false
	dontsymp           :boolean: false
	eigen123           :boolean: false
	hdrwidth           :number: 18
	intfmt             :string: % -10d
	kckorbit           :boolean: false
	madxenv            :boolean: false
	nocavglk           :boolean: false
	nocharge           :boolean: false
	noradcor           :boolean: false
	numfmt             :string: % -.10g
	prteps             :number: 1e-14
	q3chk              :boolean: false
	strfmt             :string: % -25s


.. rubric:: Footnotes

.. [#f1] MAD-NG embeds the libraries `FFTW <http://github.com/FFTW>`_ `NFFT <http://github.com/NFFT>`_ and `NLopt <http://github.com/stevengj/nlopt>`_ released under GNU (L)GPL too.
.. [#f5] MAD-NG has few thousands unit tests that do few millions checks, and it is constantly growing.
.. [#f2] Note that sending :literal:`Ctrl+D` twice from the MAD-NG prompt will quit both MAD-NG and its parent Shell...
.. [#f3] A chunk is the unit of execution in Lua (see `Lua 5.2 <http://github.com/MethodicalAcceleratorDesign/MADdocs/blob/master/lua52-refman-madng.pdf>`_ §3.3.2).
.. [#f4] The online help is completed, updated and revised as the application evolves, its examples run as is.
