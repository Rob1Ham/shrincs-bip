import unittest
from unittest.mock import patch

from impl.shrincs import FXMSS_SHAPE_BALANCED, Err, InvalidFxmssStructure, shrincs_keygen


class KeygenDepthTest(unittest.TestCase):
  def test_balanced_depth_byte(self):
    # Isolate the depth check. A real depth-32 tree would need 2**32 leaves.
    with (
      patch("impl.shrincs.xmss_node", return_value=bytes(16)),
      patch("impl.shrincs.fxmss_node", return_value=bytes(16)),
    ):
      for depth in range(256):
        with self.subTest(depth=depth):
          structure = bytes([FXMSS_SHAPE_BALANCED, depth])
          result = shrincs_keygen(bytes(48), structure)
          if 1 <= depth <= 32:
            self.assertIsInstance(result, tuple)
          else:
            self.assertEqual(result, Err(InvalidFxmssStructure()))
