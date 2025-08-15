import pandas
from q2_types.feature_table import FeatureTable, Frequency
from q2_types.feature_data import FeatureData, Taxonomy
from qiime2.plugin import (Plugin, Citations, Bool)
import q2_conduit
from q2_conduit._formats_and_types import (
    ConduitCountTable, ConduitCountFormat, ConduitCountDirectoryFormat,
    ConduitTaxonomyTable, ConduitTaxonomyFormat,
    ConduitTaxonomyDirectoryFormat,)


plugin = Plugin(
    name=q2_conduit.__plugin_name__,
    version=q2_conduit.__version__,
    website=q2_conduit.__url__,
    package=q2_conduit.__package_name__,
    citations=Citations.load(
        q2_conduit.__citations_fname__, package=q2_conduit.__package_name__),
    description=q2_conduit.__long_description__,
    short_description=q2_conduit.__description__,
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
