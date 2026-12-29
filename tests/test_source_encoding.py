from __future__ import annotations

from pathlib import Path

import pytest
from conftest import TESTS_ROOT

from sphinxext.rediraffe import create_graph

TYPE_CHECKING = False
if TYPE_CHECKING:
    from sphinx.application import Sphinx


class TestSourceEncoding:
    @pytest.fixture(scope='module')
    def rootdir(self):
        return TESTS_ROOT / 'roots' / 'ext'

    @pytest.mark.sphinx('html', testroot='bom')
    def test_utf8_bom_redirects_file(self, app: Sphinx, ensure_redirect):
        # Sphinx's default source_encoding is 'utf-8-sig', which drops a BOM.
        app.build()
        assert app.statuscode == 0
        assert not (Path(app.outdir) / '\ufeffanother.html').exists()
        ensure_redirect('another.html', 'index.html')


def test_create_graph_respects_encoding_argument(tmp_path: Path):
    path = tmp_path / 'redirects.txt'
    path.write_bytes('caf\u00e9.rst index.rst\n'.encode('latin-1'))
    assert create_graph(path, encoding='latin-1') == {'caf\u00e9.rst': 'index.rst'}
