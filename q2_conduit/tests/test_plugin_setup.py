import unittest

import q2_conduit
from q2_conduit.plugin_setup import plugin as conduit_plugin


class PluginSetupTests(unittest.TestCase):

    def test_plugin_setup(self):
        self.assertEqual(conduit_plugin.name, q2_conduit.__plugin_name__)
