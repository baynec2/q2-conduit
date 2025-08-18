from q2_conduit import (
    ConduitCountTable, ConduitTaxonomyTable,
    ConduitCountDirectoryFormat, ConduitTaxonomyDirectoryFormat,
    PACKAGE_NAME)

from qiime2.plugin.testing import TestPluginBase


class TestTypes(TestPluginBase):
    package = f'{PACKAGE_NAME}.tests'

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
