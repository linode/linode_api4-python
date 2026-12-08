from test.unit.base import ClientBaseCase

from linode_api4.common import Price, RegionPrice


class LongviewGroupTest(ClientBaseCase):
    """
    Tests methods of the LongviewGroup
    """

    def test_get_clients(self):
        """
        Tests that a list of LongviewClients can be retrieved
        """
        r = self.client.longview.clients()

        self.assertEqual(len(r), 2)
        self.assertEqual(r[0].label, "test_client_1")
        self.assertEqual(r[0].id, 1234)
        self.assertEqual(r[1].label, "longview5678")
        self.assertEqual(r[1].id, 5678)

    def test_client_create(self):
        """
        Tests that creating a client calls the api correctly
        """
        with self.mock_post("longview/clients/5678") as m:
            client = self.client.longview.client_create()

            self.assertIsNotNone(client)
            self.assertEqual(client.id, 5678)
            self.assertEqual(client.label, "longview5678")

            self.assertEqual(m.call_url, "/longview/clients")
            self.assertEqual(m.call_data, {})

    def test_client_create_with_label(self):
        """
        Tests that creating a client with a label calls the api correctly
        """
        with self.mock_post("longview/clients/1234") as m:
            client = self.client.longview.client_create(label="test_client_1")

            self.assertIsNotNone(client)
            self.assertEqual(client.id, 1234)
            self.assertEqual(client.label, "test_client_1")

            self.assertEqual(m.call_url, "/longview/clients")
            self.assertEqual(m.call_data, {"label": "test_client_1"})

    def test_update_plan(self):
        """
        Tests that you can submit a correct longview plan update api request
        """
        with self.mock_post("/longview/plan") as m:
            result = self.client.longview.longview_plan_update("longview-100")
            self.assertEqual(m.call_url, "/longview/plan")
            self.assertEqual(
                m.call_data["longview_subscription"], "longview-100"
            )
            self.assertEqual(result.id, "longview-10")
            self.assertEqual(result.clients_included, 10)
            self.assertEqual(result.label, "Longview Pro 10 pack")
            self.assertIsNotNone(result.price)

    def test_get_subscriptions(self):
        """
        Tests that Longview subscriptions can be retrieved
        """

        with self.mock_get("longview/subscriptions") as m:
            r = self.client.longview.subscriptions()
            self.assertEqual(m.call_url, "/longview/subscriptions")

        self.assertEqual(len(r), 4)

        expected_results = (
            ("longview-10", "Longview Pro 10 pack"),
            ("longview-100", "Longview Pro 100 pack"),
            ("longview-3", "Longview Pro 3 pack"),
            ("longview-40", "Longview Pro 40 pack"),
        )

        for result, (expected_id, expected_label) in zip(r, expected_results):
            self.assertEqual(result.id, expected_id)
            self.assertEqual(result.label, expected_label)

    def test_list_types(self):
        """
        Tests that listing longview types returns the correct data
        """
        types = self.client.longview.types()
        self.assertEqual(len(types), 1)
        self.assertEqual(types[0].id, "longview-3")
        self.assertEqual(types[0].label, "Longview Pro 3 pack")

        self.assertIsInstance(types[0].price, Price)
        self.assertEqual(types[0].price.hourly, 0.03)
        self.assertEqual(types[0].price.monthly, 20)

        self.assertEqual(len(types[0].region_prices), 2)
        self.assertIsInstance(types[0].region_prices[0], RegionPrice)
        self.assertEqual(types[0].region_prices[0].id, "us-east")
        self.assertEqual(types[0].region_prices[0].hourly, 0.036)
        self.assertEqual(types[0].region_prices[0].monthly, 24)
        self.assertEqual(types[0].region_prices[1].id, "eu-west")
        self.assertEqual(types[0].region_prices[1].hourly, 0.042)
        self.assertEqual(types[0].region_prices[1].monthly, 28)

        self.assertEqual(types[0].transfer, 0)
