from ._plugin import extract
from ._formats_and_types import (
    ConduitCountTable, ConduitCountFormat,
    ConduitCountDirectoryFormat,
    ConduitTaxonomyTable, ConduitTaxonomyFormat,
    ConduitTaxonomyDirectoryFormat)
from . import _version
__version__ = _version.get_versions()['version']

__name__ = 'q2-conduit'
__plugin_name__ = 'conduit'
__package_name__ = 'q2_conduit'
__description__ = 'Plugin to import Conduit results into QIIME 2.'
__long_description__ = ('This QIIME 2 plugin imports Conduit results into '
                        'artifacts for use in QIIME 2.')
__license__ = 'BSD-3-Clause'
__author__ = 'Amanda Birmingham'
__email__ = 'abirmingham@ucsd.edu'
__url__ = 'https://github.com/biocore/q2-conduit'
__citations_fname__ = 'citations.bib'

__all__ = ['extract', 'ConduitCountTable', 'ConduitCountFormat',
           'ConduitCountDirectoryFormat', 'ConduitTaxonomyTable',
           'ConduitTaxonomyFormat', 'ConduitTaxonomyDirectoryFormat']
