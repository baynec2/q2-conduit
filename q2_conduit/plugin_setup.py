import pandas
from q2_types.feature_table import FeatureTable, Frequency
from q2_types.feature_data import FeatureData, Taxonomy
from qiime2.plugin import (Plugin, Citations)
import q2_conduit
from q2_conduit._formats_and_types import (
    ConduitCountTable, ConduitCountFormat, ConduitCountDirectoryFormat,
    ConduitTaxonomyTable, ConduitTaxonomyFormat,
    ConduitTaxonomyDirectoryFormat,)


plugin = Plugin(
    name=q2_conduit.PLUGIN_NAME,
    version=q2_conduit.__version__,
    website=q2_conduit.URL,
    package=q2_conduit.PACKAGE_NAME,
    citations=Citations.load(
        q2_conduit.CITATIONS_FNAME, package=q2_conduit.PACKAGE_NAME),
    description=q2_conduit.LONG_DESCRIPTION,
    short_description=q2_conduit.DESCRIPTION,
)

plugin.register_formats(ConduitCountFormat, ConduitCountDirectoryFormat)
plugin.register_semantic_types(ConduitCountTable)
plugin.register_semantic_type_to_format(
    ConduitCountTable, ConduitCountDirectoryFormat)

plugin.register_semantic_types(ConduitTaxonomyTable)
plugin.register_formats(ConduitTaxonomyFormat,
                        ConduitTaxonomyDirectoryFormat)
plugin.register_semantic_type_to_format(
    ConduitTaxonomyTable, ConduitTaxonomyDirectoryFormat)


@plugin.register_transformer
# load a ConduitCountFormat into a dataframe
def _1(ff: ConduitCountFormat) -> pandas.DataFrame:
    result = pandas.read_csv(str(ff), sep='\t', header=0)
    return result


@plugin.register_transformer
# load a ConduitTaxonomyFormat into a dataframe
def _2(ff: ConduitTaxonomyFormat) -> pandas.DataFrame:
    result = pandas.read_csv(str(ff), sep='\t', header=0)
    return result


plugin.methods.register_function(
    function=q2_conduit.extract,
    name='Extract Conduit data for use in QIIME.',
    description=(
        'Extract Conduit data into a feature table and a feature taxonomy.'),
    inputs={'conduit_counts': ConduitCountTable,
            'conduit_taxonomy': ConduitTaxonomyTable},
    input_descriptions={
        'conduit_counts': "Conduit counts per protein per sample.",
        'conduit_taxonomy': 'Conduit-provided per protein taxonomy info.'},
    parameters={},
    outputs=[('table', FeatureTable[Frequency]),
             ('taxonomy', FeatureData[Taxonomy])],
    output_descriptions={
        'table': 'Output feature table.',
        'taxonomy': 'Output feature metadata.'},
)
