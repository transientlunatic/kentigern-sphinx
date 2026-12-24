=========
Kentigern
=========

Kentigern is a modern Sphinx_ HTML theme built on Bootstrap 5.
It provides a three-column layout (site-wide table of contents / content /
page-local table of contents), a dark-mode toggle with
``prefers-color-scheme`` detection, code-copy buttons, and mobile-friendly
responsive design via an off-canvas navigation drawer.

Features
========

* **Bootstrap 5** — no jQuery dependency.
* **Three-column layout** — global site TOC on the left, local page TOC on
  the right, collapsing gracefully on smaller viewports.
* **Dark mode** — follows the OS preference automatically; a toggle button
  lets users override it.  The preference is persisted in ``localStorage``.
* **Code copy buttons** — every code block gets a one-click copy button.
* **Off-canvas mobile TOC** — the full site TOC is accessible on mobile via
  a "Contents" button in the navbar.
* **Accessibility** — skip-navigation link, ARIA labels, correct DOM order.
* **Steps extension** — ``kentigern.ext.steps`` provides a ``steps``
  directive for numbered step-by-step procedures.
* **Webpack build pipeline** — all CSS and JS are compiled from SCSS/ES
  source and bundled with webpack.

Installation
============

Install from PyPI_::

    pip install kentigern

Then add to your Sphinx ``conf.py``::

    extensions = [
        # optional — add the steps directive
        "kentigern.ext.steps",
    ]

    html_theme = "kentigern"

Configuration
=============

Kentigern supports the following ``html_theme_options`` keys:

``navbar_title``
    Brand title shown in the navbar.  Defaults to the project name.

``navbar_links``
    List of extra links to add to the navbar, as a list of
    ``(title, url, external)`` triples.

``globaltoc_depth``
    Maximum depth to render in the global site TOC.  Defaults to ``-1``
    (unlimited).

Styling
=======

Colours, type, spacing and corner radii come from the `Kentigern design
system`_. The tokens are available as CSS custom properties, so a project's own
stylesheet can use them and follow the light/dark toggle::

    .my-callout {
        color: var(--ink);
        background: var(--surface-raised);
        border: 1px solid var(--rule);
    }

Code blocks use a matching Pygments style. If your ``conf.py`` sets
``pygments_style``, that takes precedence; remove it to use the theme's own.

Line length and margin notes
----------------------------

Prose stops at about 75 characters a line. On screens of 1400 px and up, the
space beside it holds footnotes, figure captions and the ``sidebar`` directive.
There is nothing to configure: write ordinary footnotes, and narrower screens
show them as usual. A footnote cited in a table or a heading stays in the
footnote list.

To let a block use the full width of the page, give it a class::

    .. container:: full-width

       A wide interactive figure, for example.

Refreshing the tokens
---------------------

To refresh the vendored tokens from a checkout of the design system::

    make tokens KENTIGERN=../kentigern

Changelog
=========

See `HISTORY.rst <HISTORY.rst>`_ for the full version history.

Licence
=======

Kentigern is released under the `MIT licence`_.

.. _Sphinx: https://www.sphinx-doc.org/
.. _Bootstrap 5: https://getbootstrap.com/
.. _Kentigern design system: https://github.com/transientlunatic/kentigern
.. _PyPI: https://pypi.org/project/kentigern/
.. _MIT licence: LICENSE.txt
