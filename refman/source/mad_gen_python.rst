Python
======

MAD-NG can be driven from Python with the package PyMAD-NG (:literal:`pymadng`), developed in its own repository `MAD-NG.py <https://github.com/MethodicalAcceleratorDesign/MAD-NG.py>`_ and documented at `pymadng.readthedocs.io <https://pymadng.readthedocs.io/en/latest/>`_. PyMAD-NG runs MAD-NG as a subprocess and communicates with it through pipes: Python sends MAD-NG scripts as strings, and MAD-NG sends back data on request. This chapter gives the installation and the basic use of PyMAD-NG, and describes the MAD-NG side of the communication, i.e. the object :literal:`py` available to the scripts sent by Python.

Installation
------------

PyMAD-NG is installed from `PyPI <https://pypi.org/project/pymadng/>`_ with:

.. code-block:: text

    pip install pymadng

It requires Python 3.11 or later and NumPy. The conversion of the *mtables* into data frames (method :literal:`to_df`) requires :literal:`pandas`, and returns a :literal:`TfsDataFrame` if the optional package :literal:`tfs-pandas` is installed (:literal:`pip install pymadng[tfs]`), a :literal:`pandas.DataFrame` otherwise. The package includes a MAD-NG executable for Linux and macOS, used by default, and another executable can be selected with the argument :literal:`mad_path`, e.g. :expr:`MAD(mad_path="/path/to/mad")`.

Basic Use
---------

Creating a :literal:`MAD` object starts a MAD-NG process, which is stopped when the object is closed or deleted, e.g. at the end of a :literal:`with` block. The method :literal:`send` sends a MAD-NG script (or a value expected by :literal:`py:recv()`) and returns the :literal:`MAD` object, and the method :literal:`recv` returns the next value sent by MAD-NG with :literal:`py:send`:

.. code-block:: python

    from pymadng import MAD

    with MAD() as mad:
        mad.send("""
          local sequence, beam, twiss in MAD
          local quadrupole in MAD.element
          seq = sequence 'fodo' { l=10, refer='entry',
            quadrupole 'qf' { at=0, l=1, k1= 0.3 },
            quadrupole 'qd' { at=5, l=1, k1=-0.3 },
          }
          seq.beam = beam { particle='proton', energy=450 }
          tbl = twiss { sequence=seq }
          py:send(tbl.q1)
        """)
        print(mad.recv())                  # tune q1: 0.24588920495791677
        df = mad.tbl.to_df()               # mtable as a data frame (pandas)
        print(df[["name", "s", "beta11"]])

The communication is first in, first out, hence the two rules:

.. important::
    - **Before receiving data from MAD-NG, MAD-NG must be asked to send it**, e.g. :expr:`mad.send("py:send(a)")` before :literal:`mad.recv()`.
    - **Before sending data to MAD-NG, MAD-NG must be told to receive it**, e.g. :expr:`mad.send("a = py:recv()")` before :literal:`mad.send(42)`.

Otherwise the Python process waits forever. The main methods of the :literal:`MAD` object are:

- :literal:`send(data)` and :literal:`recv([name])`, the low level communication;
- :literal:`send_vars(name=value, ...)` and :literal:`recv_vars(name, ...)`, to set and get MAD-NG variables by name;
- :literal:`mad["name"] = value` and :literal:`mad["name"]`, the same for one variable, and :literal:`mad.name` for the value of a MAD-NG variable, which is a reference for the objects, tables and functions, e.g. :literal:`mad.MAD.twiss`, whose attributes and calls are evaluated by MAD-NG (high level interface); :expr:`mad.name = value` sets a Python attribute, not a MAD-NG variable;
- :literal:`import_module(module, name, ...)` and :literal:`import_file(path, name, ...)`, to import names of MAD-NG modules or files into the environment;
- :literal:`recv_and_exec(context)`, to execute the Python code sent by MAD-NG, e.g. to compute in Python from a MAD-NG script.

The errors of MAD-NG raise a Python :literal:`RuntimeError` at the next :literal:`recv` (argument :literal:`raise_on_madng_error`, default :const:`True`), whose message refers to the error output of MAD-NG where the error and its traceback are written, the argument :literal:`stdout` redirects the output of MAD-NG, e.g. to a file, and :literal:`debug=True` enables the debug mode and the history of the commands (method :literal:`history`). See the documentation of PyMAD-NG for the complete interface, the conversions of the types between Python (NumPy) and MAD-NG, and the examples.

MAD-NG side
-----------

On the MAD-NG side, the process started by Python runs a loop that receives strings from Python, compiles them as MAD-NG scripts and runs them in an environment where the object :literal:`py` (named after the communication object, :literal:`py` by default) is defined. The errors raised by the scripts are written on the standard error stream of MAD-NG, and also sent to Python if the error handling is enabled. The object :literal:`py` provides the following methods:

**send**
	A *method* :literal:`(a, [dat])` sending the value :literal:`a` to Python and returning :literal:`py`, i.e. the calls can be chained. The supported types are :const:`nil`, *boolean*, *string*, *number* (sent as an integer if its value is a 32-bit integer, e.g. :const:`1.0` is received as the Python :literal:`int` :const:`1` and :const:`-0.0` as :const:`0`, the sign of zero being lost), *complex*, *matrix*, *cmatrix*, *imatrix*, *range* (or integer range), *logrange*, *monomial*, *tpsa* and *ctpsa*. A *table* is sent by reference, unless :literal:`dat` is :const:`true`, then it is sent by value as a *list* (or a *dict* if it has non-integer keys), its items being sent as by :literal:`py:send(item)`, i.e. the nested tables by reference. The *objects* (e.g. elements, sequences, mtables), the *functions* and the tables with a metatable are always sent by reference. Other types raise the error :literal:`"unsupported data type"`.

**recv**
	A *method* :literal:`()` returning the next value received from Python, with the same types as :literal:`send`, except the *tpsa* and *ctpsa* that are returned as a *table* holding the *list* of the monomials (as *strings*) and the pairs (monomial, coefficient), e.g. :literal:`t[1]` is :literal:`"10"` and :literal:`t[t[1]]` its coefficient. A reference received from Python is evaluated in the environment of the communication object.

For example, :expr:`py:send(tbl, true)` sends the content of the *table* :literal:`tbl`, while :expr:`py:send(tbl)` sends a reference to it, which can be used from Python to access its content as for objects.

Verified properties
-------------------

The MAD-NG side was checked by driving the process started with the command line of PyMAD-NG, :literal:`mad -q -e "MAD.pymad 'py' {_dbg = false} :__ini(fd)"`, from a minimal implementation of the protocol, and the Python side was checked against the sources of PyMAD-NG 0.10.0:

- the example above returns :literal:`q1 = 0.24588920495791677` and :literal:`beta11[1] = 15.383765143820275`, the values of the same script run by MAD-NG alone, bit for bit, the numbers being sent as their 8 bytes;
- :literal:`2^31-1`, :const:`1.0` and :const:`-0.0` are sent as integers, :literal:`2^31`, :const:`0.5` and :const:`-inf` as floating point numbers;
- :expr:`py:send({1,2,3}, true)` gives a list, :expr:`py:send({1,2,a=3}, true)` a dictionary with the keys 1, 2 and :literal:`"a"`, :expr:`py:send({1,{2}}, true)` a list whose second item is a reference, :expr:`py:send({1,2})` and the objects (even with :literal:`dat=true`) a reference;
- the integer ranges are sent as three integers, the other ranges as start, stop and size, the matrices as their dimensions and their data;
- with the error handling enabled (:literal:`raise_on_madng_error=True`), a script error, or an unsupported type such as :literal:`io.stdin`, sends the error tag to Python and writes the message and the traceback on the error stream, then the loop continues with the next script.

