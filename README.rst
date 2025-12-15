torch_blue - A PyTorch-like framework for Bayesian learning and uncertainty estimation
--------------------------------------------------------------------------------------

.. image:: https://raw.githubusercontent.com/RAI-SCC/torch_blue/main/docs/source/images/logo.svg

| |license| |docs| |pypi-version| |python-version| |black| |codecov|

.. |pypi-version| image:: https://img.shields.io/pypi/v/torch-blue
.. |black| image:: https://img.shields.io/badge/code%20style-black-000000.svg
   :target: https://github.com/psf/black
.. |codecov| image:: https://codecov.io/gh/RAI-SCC/torch_blue/graph/badge.svg
   :target: https://codecov.io/gh/RAI-SCC/torch_blue
.. |python-version| image:: https://img.shields.io/badge/Python-3.9+-blue.svg
   :target: https://www.python.org/downloads/
.. |license| image:: https://img.shields.io/badge/License-BSD_3--Clause-blue.svg
   :target: https://opensource.org/licenses/BSD-3-Clause
.. |docs| image:: https://readthedocs.org/projects/torch-blue/badge/?version=latest
   :target: https://torch-blue.readthedocs.io/en/latest/?badge=latest

===============================================================

``torch_blue`` provides a simple way for non-expert users to implement and train Bayesian
Neural Networks (BNNs). Currently, it only supports Variational Inference (VI), but will
hopefully grow and expand in the future. To make the user experience as easy as possible
most components mirror components from `PyTorch <https://pytorch.org/docs/stable/index.html>`__.

:ref:`installation`

.. _installation:
Installation
^^^^^^^^^^^^

We heavily recommend installing ``torch_blue`` in a dedicated Python3.9+
`virtual environment <https://docs.python.org/3/library/venv.html>`__. You can install
``torch_blue`` from PyPI:
.. code:: console
    $ pip install torch-blue
Alternatively, you can install `torch_blue` locally. To achieve this, there
are two steps you need to follow:

1. Clone the repository:
.. code:: console
    $ git clone https://github.com/RAI-SCC/torch_blue
2. Install the code locally

```console
$ pip install -e .
```

To get the development dependencies, run:

```console
$ pip install -e .[dev]
```

For additional dependencies required if you want to run scripts from the scripts
directory, run:

```console
$ pip install -e .[scripts]
```


## Documentation

Documentation is available online at [readthedocs](https://torch-blue.readthedocs.io).
