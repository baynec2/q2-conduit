from q2_conduit import (
    __package_name__, ConduitCountFormat, ConduitTaxonomyFormat)
from qiime2.plugin import ValidationError
from qiime2.plugin.testing import TestPluginBase


class TestConduitCountTableFormat(TestPluginBase):
    package = f'{__package_name__}.tests'

    def test_conduitcounttable_format_valid(self):
        filenames = ['protein_group_matrix_short.tsv']
        filepaths = [self.get_data_path(filename)
                     for filename in filenames]

        for filepath in filepaths:
            test_format = ConduitCountFormat(filepath, mode='r')
            test_format.validate()

    def test_conduitcounttable_format_invalid(self):
        filenames = ['protein_group_matrix_empty.tsv',
                     'protein_group_matrix_short_missing_col.tsv',
                     'protein_group_matrix_short_no_samples.tsv']
        filepaths = [self.get_data_path(filename)
                     for filename in filenames]

        for filepath in filepaths:
            with self.assertRaisesRegex(ValidationError, r'Expected '):
                test_format = ConduitCountFormat(filepath, mode='r')
                test_format.validate()


class TestConduitTaxonomyFormat(TestPluginBase):
    package = f'{__package_name__}.tests'

    def test_conduittaxonomy_format_valid(self):
        filenames = ['database_taxonomy_short.tsv']
        filepaths = [self.get_data_path(filename)
                     for filename in filenames]

        for filepath in filepaths:
            test_format = ConduitTaxonomyFormat(filepath, mode='r')
            test_format.validate()

    def test_conduittaxonomy_format_invalid(self):
        filenames = [
            # empty data section
            'database_taxonomy_empty.tsv',
            # missing column "family"
            'database_taxonomy_short_missing_col.tsv'
        ]
        filepaths = [self.get_data_path(filename)
                     for filename in filenames]

        for filepath in filepaths:
            with self.assertRaisesRegex(ValidationError, r'Expected '):
                test_format = ConduitTaxonomyFormat(filepath, mode='r')
                test_format.validate()
