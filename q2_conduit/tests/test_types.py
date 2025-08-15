from q2_conduit import (
    ConduitCountTable, ConduitTaxonomyTable,
    ConduitCountDirectoryFormat, ConduitTaxonomyDirectoryFormat,
    __package_name__)

from qiime2.plugin.testing import TestPluginBase


class TestTypes(TestPluginBase):
    package = f'{__package_name__}.tests'

    def test_conduitcounttable_semantic_types_registration(self):
        self.assertRegisteredSemanticType(ConduitCountTable)
        self.assertSemanticTypeRegisteredToFormat(
            ConduitCountTable,
            ConduitCountDirectoryFormat)

    def test_conduittaxonomytable_semantic_types_registration(self):
        self.assertRegisteredSemanticType(ConduitTaxonomyTable)
        self.assertSemanticTypeRegisteredToFormat(
            ConduitTaxonomyTable,
            ConduitTaxonomyDirectoryFormat)
