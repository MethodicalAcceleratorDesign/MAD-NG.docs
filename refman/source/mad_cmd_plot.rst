Plot
====
.. _ch.cmd.plot:

The :literal:`plot` command provides a simple interface to the `Gnuplot <http://www.gnuplot.info>`_ application. The Gnuplot release 5.2 or higher must be installed and visible in the user :literal:`PATH` by MAD to be able to run this command.

Command synopsis
----------------
.. _sec.plot.synop:

.. code-block:: lua
	:name: fig-plot-synop
	:caption: Synopsis of the :literal:`plot` command with default setup.

	cmd = plot {
	  -- stream id
	  sid         = 1,          -- 1 <= n <= 25

	  -- windows setup
	  term        = "qt",
	  wsizex      = 800,        -- x > 0
	  wsizey      = 500,        -- y > 0

	  -- output
	  output      = nil,        -- ("filename") -> pdf | number -> wid
	  closewin    = true,       -- boolean, close all plots windows on exit or not
	  scrdump     = nil,        -- ("filename")

	  -- title
	  name       = nil,         -- default: table.name
	  date       = nil,         -- default: table.date
	  time       = nil,         -- default: table.time

	  -- table or data input
	  data        = nil,        -- { x=tbl.x, y=vec } (precedence over table)
	  table       = nil,        -- mtable
	  tablerange  = nil,        -- compatible table range

	  -- sequence and survey input
	  sequence    = nil,        -- seq | { seq1, seq2, ... } | "keep"
	  range       = nil,        -- sequence iterator range
	  nturn       = 1,          -- sequence iterator nturn, n >= 1
	  misalign    = nil,        -- survey misalign level
	  s0          = nil,        -- s0                | {s0, s0, ...}
	  X0          = {0, 0, 0},  -- {x, y, z }        | { {...}, {...}, ...}
	  A0          = nil,        -- {theta, phi, psi} | { {...}, {...}, ...}
	  W0          = nil,        -- W0                | {W0, W0, ...}

	  -- layout style
	  laypos      = "top",      -- "top" | "bottom" | "middle" | "middle0" | "in" | 0 < y < 1
	  laysize     = nil,        -- 0 < y < 1
	  layonly     = nil,        -- boolean
	  laydisty    = 0,          -- y >= 0 | { y1, y2, ... }
	  laydistx    = 0,          -- x >= 0 | { x1, x2, ... }
	  layshift    = 0,          -- x >= 0
	  layproj     = nil,        -- 3x3 matrix or string ("XZ", "-XZ", "X-Z", ..., "-Z-X")
	  layangle    = true,       -- boolean
	  elemsel     = ftrue,      -- element selector (i.e. predicate)
	  elemname    = true,       -- boolean
	  elemwidth   = nil,        -- unsigned size of element before elemscale
	  elemscale   = 1,          -- multiplier or default size
	  elemshift   = true,       -- boolean (shift element based on strength (quadrupole etc.))
	  kindcolor   = true,       -- {
	                            --   quadrupole = "blue",
	                            --   sbend = {
	                            --     fillcolor = "red",
	                            --     fillstyle = "solid",
	                            --     linecolor = "green",
	                            --     dashtype  = "..  ",
	                            --   }
	                            -- }
	                            -- true  -> use default
	                            -- false -> no color

	  -- axis selection (and names)
	  x1y1        = nil,        -- x1y1 = { x1 = {"y1", "y2"}, x2 = {"y3", "y4"}}
	  x1y2        = nil,        -- x1y1 = { x1 = {"y1", "y2"}, x2 = "y3"}
	  x2y1        = nil,        -- x1y1 = { x2 = {"y1", "y2"}, "y3"},
	  x2y2        = nil,        -- x1y1 = { x1 = {"y1", "y2"}},
	                            -- x1y1 = { x2 = "y1", "y2"},
	                            -- x1y1 = { x1 = "y1"},
	                            -- x1y1 = {"y1", "y2"},
	                            -- x1y1 = "y1",

	  -- labels
	  title       = "${name} MAD ${version} ${date} ${time}",
	  legend      = nil,        -- { y = "distance" }
	  xlabel      = nil,        -- strings
	  ylabel      = nil,        -- strings
	  x2label     = nil,        -- strings
	  y2label     = nil,        -- strings

	  -- axis ranges
	  xrange      = nil,        -- { min, max }
	  yrange      = nil,        -- { min, max }
	  x2range     = nil,        -- { min, max }
	  y2range     = nil,        -- { min, max }

	  -- plot customization
	  prolog      = nil,        -- string
	  epilog      = nil,        -- string
	  plotcfg     = nil,        -- string
	  plotcmd     = nil,        -- string
	  plotvar     = nil,        -- table

	  -- plot style
	  originx     = nil,        -- 0 < x < 1
	  originy     = nil,        -- 0 < y < 1
	  psizex      = nil,        -- 0 < x < 1
	  psizey      = nil,        -- 0 < y < 1

	  -- data style
	  smooths     = nil,        -- { y = "csplines" }
	  styles      = nil,        -- { y = "lines"    }
	  colors      = nil,        -- { y = "green"    }
	  dashtypes   = nil,        -- { y = "..-- "    }
	  linewidths  = nil,        -- { y = 2.3        }
	  pointtypes  = nil,        -- { y = 2          }
	  pointsizes  = nil,        -- { y = 2.3        }
	  datastyles  = { },        -- { y = { style = "lines", color = "blue"} }

	  -- decoration
	  font        = nil,        -- string
	  fontsize    = nil,        -- n > 0
	  titlefont   = nil,        -- string
	  titlesize   = nil,        -- n > 0
	  legendfont  = nil,        -- string
	  legendsize  = nil,        -- n > 0
	  legendpos   = "left top", -- string
	  grid        = nil,        -- string
	  border      = nil,        -- 0 <= n <= 15

	  -- object shift
	  objshft     = 1000000,    -- n >= 0
	}

The :literal:`plot` command format is summarized in :numref:`fig-plot-synop`, including the default setup of the attributes. The command generates a Gnuplot script from its attributes and sends it to a Gnuplot instance managed by the :ref:`gplot <sec.plot.gplot>` object. The data come from the columns of an *mtable* or from *vectors* and *lists*, and the layout of one or several sequences can be drawn above, below or inside the plot. A plot created with :expr:`exec=false` is not executed and keeps its setup for later plots by inheritance, e.g. :expr:`local myplt = plot { ..., exec=false }` then :expr:`myplt { table=tbl }`.

The :literal:`plot` command returns itself, and raises an error for invalid attributes (e.g. unknown columns of the abscissa or of the ordinates, :literal:`sid` out of range, element kinds without shape) or if Gnuplot cannot be started.

Output and windows
------------------

**sid**
	A *number* :math:`1 \leq n \leq 25` specifying the stream id, i.e. the Gnuplot instance (process) used by the command, see :ref:`gplot <sec.plot.gplot>`. Several instances are useful to create several pdf files at the same time, as changing the name of the output pdf closes the previous one, or to have several interactive windows, as only the last window of an instance is interactive. (default: :const:`1`).

**term**
	A *string* specifying the Gnuplot windows terminal, e.g. :literal:`"qt"` or :literal:`"wxt"`. (default: :literal:`"qt"`).

**wsizex**, **wsizey**
	A *number* specifying the width and the height of the window [pixels]. (default: :const:`800` and :const:`500`).

**output**
	A *number* specifying the id of the window of the terminal :literal:`term`, a single Gnuplot instance having possibly several windows, or a *string* specifying the name of the pdf file generated with the terminal :literal:`pdfcairo`. (default: :const:`nil`, i.e. the window of the terminal).

**closewin**
	A *logical* specifying to close the plot windows at the exit of MAD. (default: :const:`true`).

**scrdump**
	A *string* specifying the name of the file where the Gnuplot script is saved. (default: :const:`nil`, i.e. not saved).

Example: :expr:`plot { ..., output=2 }` plots in the window 2 of the terminal :literal:`qt`, and :expr:`plot { ..., output="plot.pdf", scrdump="plot.gp" }` generates the pdf file :file:`plot.pdf` and saves the script in :file:`plot.gp`.

Data
----

**table**
	An *mtable* containing the columns to plot, selected by their names in the axes attributes. (default: :const:`nil`).

**tablerange**
	A *range* restricting the rows of :literal:`table` to plot, compatible with the method :literal:`range_of` of the mtables. (default: :const:`nil`).

**data**
	A *mappable* of columns, i.e. *vectors* or *lists* of numbers of correct length, with precedence over the columns of :literal:`table`, e.g. :expr:`data={x=vec, y=lst}`. (default: :const:`nil`).

**name**, **date**, **time**
	The *strings* used by the title. (default: the name, the date and the time of :literal:`table`, the name of the plot if it was named, e.g. :expr:`plot 'myplot' {...}`).

Axes selection
--------------

**x1y1**, **x1y2**, **x2y1**, **x2y2**
	A *mappable* or a *string* selecting by their names the columns to plot and the axes to use: :literal:`x1` bottom, :literal:`x2` top, :literal:`y1` left and :literal:`y2` right (see Gnuplot axes). The keys are the columns of the abscissa and the values the column (or the *list* of columns) of the ordinates. If no abscissa is given, the indexes of the rows are used. (default: :const:`nil`).

	Example: :expr:`x1y1 = { x1 = {"y1", "y2"}, x2 = "y3", "y4" }, x2y2 = { x3 = "y5" }` plots :literal:`y1` and :literal:`y2` against :literal:`x1`, :literal:`y3` against :literal:`x2` and :literal:`y4` against the indexes of the rows on the axes :literal:`x1y1`, and :literal:`y5` against :literal:`x3` on the axes :literal:`x2y2`.

Labels and ranges
-----------------

**title**
	A *string* specifying the title of the plot, interpolated with :literal:`name`, :literal:`version`, :literal:`date` and :literal:`time` (see :literal:`strinter` in :doc:`Miscellaneous Functions <mad_mod_miscfuns>`). (default: :literal:`"${name} MAD ${version} ${date} ${time}"`).

**legend**
	A *mappable* specifying the legend of each plotted column, e.g. :expr:`legend={y1="My legend 1"}`, where :const:`false` removes the legend of a column, or :const:`false` to remove all the legends. (default: :const:`nil`, i.e. the names of the columns).

**xlabel**, **ylabel**, **x2label**, **y2label**
	A *string* specifying the label of the axis. (default: :const:`nil`).

**xrange**, **yrange**, **x2range**, **y2range**
	A *list* :literal:`{min, max}` specifying the range of the axis. If the second value is lower than the first one, the axis is reversed. (default: :const:`nil`, i.e. autoscale).

Layout
------

**sequence**
	A *sequence* or a *list* of sequences to display in the layout part of the plot, or :literal:`"keep"` to keep the layout of the previous plot of the same Gnuplot instance, the attribute :literal:`range` being then ignored with a warning. (default: :const:`nil`).

**range**
	A *range* (or a *list* of ranges matching the list of sequences) restricting the layout of each sequence. (default: :const:`nil`).

**nturn**, **s0**, **X0**, **A0**, **W0**, **misalign**
	The attributes of the :doc:`survey <mad_cmd_survey>` command run to build the layout inside the plot (:expr:`laypos="in"`), possibly given as *lists* with one value per sequence, where :literal:`W0` (an orientation matrix) has precedence over :literal:`A0`. (default: :const:`1`, :const:`nil`, :expr:`{0,0,0}`, :const:`nil`, :const:`nil` and :const:`nil`).

**laypos**
	A *string* specifying the position of the layout among :literal:`"top"`, :literal:`"bottom"`, :literal:`"middle"`, :literal:`"middle0"` (at :math:`y=0`) and :literal:`"in"`, or a *number* in :math:`]0,1[` specifying its relative position along the :math:`y`-axis in screen coordinates. The value :literal:`"in"` draws the layout inside the plot using the survey of the sequences to place the elements. (default: :literal:`"top"`).

**laysize**
	A *number* in :math:`]0,1[` specifying the size taken by the layout along the :math:`y`-axis in screen coordinates. (default: :const:`nil`, i.e. :const:`0.15`, plus :const:`0.05` per sequence for a *list* of sequences, or :const:`1` if :literal:`layonly`).

**layonly**
	A *logical* specifying to draw only the layout. (default: :const:`nil`, i.e. :const:`true` if there is no data to plot).

**laydisty**, **laydistx**
	A *number* (or a *list* of numbers) specifying the vertical (resp. horizontal) positions of the sequences 2..n relatively to the first sequence. (default: :const:`0`).

**layshift**
	A *number* specifying a shift of all the sequences along the :math:`x`-axis, similar to :literal:`s0` for the survey. (default: :const:`0`).

**layproj**
	A *string* (:literal:`"XZ"`, :literal:`"-XZ"`, :literal:`"X-Z"`, :literal:`"-X-Z"`, :literal:`"ZX"`, ...) or a :math:`3\times 3` *matrix* specifying the projection of the survey for :expr:`laypos="in"`, the first letter giving the plot :math:`x`-axis and the second the plot :math:`y`-axis, e.g. :literal:`"XZ"` plots :math:`Z` against :math:`X` as :expr:`x1y1={x='z'}` for a survey table. (default: :const:`nil`, i.e. :literal:`"XZ"`).

**layangle**
	A *logical* enabling the flags :literal:`layangle` of the elements to take into account their angle in the layout drawn outside the plot, e.g. to draw the layouts of two beams around an interaction point. No element has this flag by default, it is set with :expr:`elm:select(MAD.element.flags.layangle)`, e.g. for the separation dipoles in :file:`examples/ex-lhc/ex-lhc.mad`. The beam line then turns by the angle of each flagged element at its centre, i.e. the vertical position changes by :math:`-\tan(\text{dir}\sum\text{angle})\,\Delta s` downstream, the :math:`y`-axis of the layout being the :math:`x`-axis of the survey (a positive angle bends downward). (default: :const:`true`).

**elemsel**
	A *callable* :literal:`(elm)` acting as a predicate selecting the elements to draw. (default: :literal:`ftrue`).

**elemname**
	A *logical* enabling the labels of the elements (name and kind) displayed in the interactive terminals when the mouse is over the centre of an element. (default: :const:`true`).

**elemwidth**, **elemscale**
	A *number* specifying the base width of the elements and its multiplier. (default: :const:`nil`, i.e. :const:`0.07` of the layout size, or :const:`0.02` of the diagonal of the survey for :expr:`laypos="in"`, and :const:`1`).

**elemshift**
	A *logical* specifying to shift the elements above or below the line depending on the sign of their main strength (:literal:`k1` for the quadrupoles, :literal:`k2` for the sextupoles, ..., :literal:`ks` for the solenoids), e.g. above for :math:`k_1>0`, i.e. horizontally focusing for a positive charge. The charge of the beam is not taken into account: in an electron ring, the horizontally focusing quadrupoles (:math:`k_1<0`) are drawn below the line. The bends are drawn as trapezoids whose orientation follows the sign of :literal:`angle` times the direction of the sequence. (default: :const:`true`).

**kindcolor**
	A *mappable* specifying the fill color (or a *mappable* with the fields :literal:`fillcolor`, :literal:`fillstyle`, :literal:`linecolor` and :literal:`dashtype`) of the elements per kind, :const:`true` for the default colors, :const:`false` for no color. (default: :const:`true`).

The following example plots the layout of the two LHC beams around IP5, where :literal:`laydisty` uses the mechanical separation to adjust the distance between the beams along the :math:`y`-axis, and :literal:`layshift` shifts them to their :math:`s`-position:

.. code-block:: mad

    plot {
      sequence = { lhcb1, lhcb2 },
      range    = { {"E.DS.L5.B1", "S.DS.R5.B1"}, {"E.DS.L5.B2", "S.DS.R5.B2"} },
      laydisty = lhcb2["E.DS.L5.B2"].mech_sep,
      layshift = lhcb1:spos(lhcb1:index_of("E.DS.L5.B1")),
    }

Styles
------

**styles**, **colors**, **dashtypes**, **linewidths**, **pointtypes**, **pointsizes**, **smooths**
	A *mappable* specifying per plotted column the Gnuplot style (e.g. :literal:`"lines"`, :literal:`"points"`, :literal:`"linespoints"`), color, dash type, line width, point type, point size and smoothing (e.g. :literal:`"csplines"`), see the Gnuplot manual. (default: :const:`nil`).

**datastyles**
	A *mappable* specifying per plotted column the same styles grouped in a *mappable* with the fields :literal:`style`, :literal:`color`, :literal:`dashtype`, :literal:`linewidth`, :literal:`pointtype` and :literal:`pointsize`. (default: :literal:`{}`).

**font**, **fontsize**, **titlefont**, **titlesize**, **legendfont**, **legendsize**
	A *string* (resp. a *number*) specifying the name (resp. the size) of the fonts of all the strings, of the title and of the legend. (default: :const:`nil`).

**legendpos**
	A *string* specifying the position of the legend, see the Gnuplot manual. (default: :literal:`"left top"`).

**grid**
	A *string* of Gnuplot options enabling the background grid, :const:`false` to disable it. (default: :const:`nil`, i.e. :literal:`""` unless :literal:`layonly`).

**border**
	A *number* :math:`0 \leq n \leq 15` specifying the sides of the border to draw as the sum of their codes, see the Gnuplot manual, :const:`false` to disable it. (default: :const:`nil`, i.e. :const:`15` unless :literal:`layonly`).

**originx**, **originy**, **psizex**, **psizey**
	A *number* in :math:`]0,1[` specifying the position of the origin and the size of the plot along the :math:`x` and :math:`y` axes in screen coordinates. (default: :const:`nil`, i.e. :const:`0`, :const:`0`, :const:`1` and :const:`1`).

Customization
-------------

**prolog**, **epilog**
	A *string* of Gnuplot commands inserted before and after the script of the plot, e.g. :expr:`prolog="set multiplot"` and :expr:`epilog="unset multiplot"`. (default: :const:`nil`).

**plotcfg**
	A *string* of Gnuplot commands inserted before the plot commands, e.g. :expr:`plotcfg="set pm3d map"`. (default: :const:`nil`).

**plotcmd**
	A *string* replacing the default Gnuplot plot command(s), interpolated with the variables of :literal:`plotvar`, e.g. :expr:`plotcmd="splot ${data1} matrix"`. (default: :const:`nil`).

**plotvar**
	A *mappable* of variables used to interpolate the plot commands, overriding the variables prepared by the command. (default: :const:`nil`).

**objshft**
	A *number* specifying the index of the first Gnuplot object used to draw the elements of the layout, to increase only if more than :const:`1000000` objects are drawn by the user before the layout. (default: :const:`1000000`).

The script sent to Gnuplot has the structure :literal:`[prolog]`, setup, objects (layout), data, :literal:`[plotcfg]`, plot commands (default or :literal:`plotcmd`, interpolated with :literal:`plotvar`), :literal:`[epilog]`. Each plotted data set has its own Gnuplot plot command built from the default template (one line, split here in two)

.. code-block:: text

    ${cmd${id}}${data${id}}${index${id}}${using${id}}with 
    ${style${id}}${lines${id}}${points${id}}${color${id}}${title${id}}${axes${id}}${smooth${id}}

where :literal:`${id}` is first replaced by the index of the plot command, then the numbered variables :literal:`cmd#`, :literal:`data#`, :literal:`index#`, :literal:`using#`, :literal:`style#`, :literal:`lines#`, :literal:`points#`, :literal:`color#`, :literal:`title#`, :literal:`axes#` and :literal:`smooth#` are replaced by the values prepared by the command or given in :literal:`plotvar`. For example, :expr:`plotvar={color3="linecolor 'pink' "}` overrides the color of the third data set, and :literal:`data1` holds the name of the Gnuplot datablock of the columns, e.g. for :expr:`plotcmd="splot ${data1} matrix"`.

.. _sec.plot.gplot:

Gplot
-----

The object :literal:`gplot` of the :literal:`MAD` environment manages the Gnuplot instances (processes), i.e. creates them and writes to their channel (pipe). Its unique state is the stream id :literal:`sid` of the instance it currently handles. It provides the following attribute and methods:

**sid**
	A *number* holding the stream id of the current Gnuplot instance. (default: :const:`1`).

**set_sid**
	A *method* :literal:`(n)` changing the stream id of the current Gnuplot instance, which must satisfy :math:`1 \leq n \leq 25` (an error is raised otherwise).

**write**, **printf**
	A *method* :literal:`(str)` (resp. :literal:`(fmt, ...)`) writing the *string* (resp. the formatted arguments) to the current Gnuplot instance, e.g. :expr:`gplot:printf("set xrange [%e:%e]", xmin, xmax)`.

**is_busy**
	A *method* :literal:`()` returning :const:`true` if the current Gnuplot instance is still processing the script of a plot command, without waiting. The commands sent directly with :literal:`write` and :literal:`printf` are not taken into account.

**clean_tmpfile**
	A *method* :literal:`()` removing the unused temporary files of the current MAD process and the empty folders left by other MAD processes. Each MAD process writes its Gnuplot scripts in its own folder :file:`TMP_MAD_PLOT/p<tag>` of the current directory, and Gnuplot removes each script after loading it. The folders left after a crash can be removed manually when no MAD process is running.

Examples
--------

The following example plots the beta functions of a FODO cell with its layout on top:

.. code-block:: mad

    local sequence, beam, twiss, plot in MAD
    local quadrupole in MAD.element
    local seq = sequence 'fodo' { l=10, refer='entry',
      quadrupole 'qf' { at=0, l=1, k1= 0.3 },
      quadrupole 'qd' { at=5, l=1, k1=-0.3 },
    }
    seq.beam = beam { particle='proton', energy=450 }
    local tws = twiss { sequence=seq }
    plot { table=tws, sequence=seq, x1y1={s={'beta11', 'beta22'}},
           title='FODO', output='fodo.pdf' }

The following example plots two functions from vectors:

.. code-block:: mad

    local plot, linspace in MAD
    local x = linspace(0, 2*math.pi, 50)
    plot { data={x=x, s=x:sin(), c=x:cos()}, x1y1={x={'s', 'c'}},
           styles={s='lines', c='points'}, colors={s='blue', c='red'},
           xlabel='x [rad]', ylabel='f(x)', legend={s='sin', c='cos'},
           yrange={-1.2, 1.2}, title='sin and cos', output='sincos.pdf' }

The following example plots the survey of a ring with its layout inside the plot:

.. code-block:: mad

    local sequence, survey, plot in MAD
    local quadrupole, sbend in MAD.element
    local els = {}
    for c=0,3 do
      els[#els+1] = quadrupole('qf'..c) { at=10*c  , l=1, k1= 0.3 }
      els[#els+1] = sbend     ('b'..c ) { at=10*c+3, l=4, angle=math.pi/2 }
      els[#els+1] = quadrupole('qd'..c) { at=10*c+8, l=1, k1=-0.3 }
    end
    local seq = sequence 'ring' { l=40, refer='entry', els }
    local srv = survey { sequence=seq }
    plot { table=srv, sequence=seq, laypos='in', x1y1={x='z'},
           styles={z='lines'}, title='survey', output='ring.pdf' }

The unit tests :file:`tests/utests/plot.mad` contain many other examples.

Verified properties
-------------------

The scripts generated for the examples above were saved with :literal:`scrdump` and the coordinates of the objects compared with the survey and the sequence:

- With :expr:`laypos="in"`, each element starts at the survey position of its entry along its direction, e.g. the quadrupole :literal:`qf0` of the ring example spans :math:`Z=0` to :math:`1` at :math:`X=0`, drawn on the side :math:`X>0` (outside the ring) for :math:`k_1>0` and :literal:`qd0` inside the ring. The bends are drawn along their chord, i.e. their entry direction rotated by half their angle (direction :math:`(-1,1)/\sqrt 2` for the bends of :math:`\pi/2`), as a trapezoid centred at :math:`l/2` along the chord with a long side of :math:`1.2\,l`, while the chord has the length :math:`2\rho\sin(\theta/2)`: the centre of the symbol of a strong bend is beyond the middle of the chord by half the difference, i.e. 0.20 m for the bends of the ring example (chord 3.60 m for :math:`l=4` m), and :math:`l\theta^2/48` for small angles (:math:`5\times 10^{-7}` relative for an LHC dipole).
- With the layout outside the plot, each element is centred at :math:`s_0+s+l/2+` :literal:`layshift`, e.g. 6 for a bend of length 2 at 5, and 106 with :expr:`layshift=100`. Without flag :literal:`layangle` the line stays straight, with the flag on a bend of angle 0.1 the line goes down linearly downstream of its centre with the slope :math:`\tan 0.1`, the vertical scale of the layout being that of :literal:`laysize`.
- :math:`k_1>0` focuses horizontally a positron and defocuses an electron (tracking of a quadrupole), while the layout draws both above the line.
