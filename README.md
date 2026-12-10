# SIREN (Sinusoidal Representation Network) Experiments


<!-- <div align="center">
    <table width="100%">
        <thead>
            <tr>
                <td>Dog</td>
                <td>Nature</td>
                <td>Rabbit</td>
            </tr>
        </thead>
        <tbody>
            <tr>
                <td width="33%">
                    <img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/original/dog.jpg" width="100%" />
                </td>
                <td width="33%">
                    <img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/original/nature.jpg" width="100%" />
                </td>
                <td width="33%">
                    <img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/original/rabbit.jpg" width="100%" />
                </td>
            </tr>
        </tbody>
    </table>
</div> -->

We will try to over-fit neural networks on the following images.

I have tested the models on extreme conditions for this task. Only **1000 epochs** using **Adam optimizer** with a **learning rate of 0.001** and **no weight decay**.

```py
optimizer = torch.optim.Adam(parameters, lr=0.001, weight_decay=0)

for epoch in range(1000):
	# ...
```

In all experiments I treated Omega as a **learnable parameter** being initiated at the recorded values. 

Finally, instead of using only trigonometric sine function, I used a special module alternating between sine and cosine, as the gradient of sine and cosine are identical only shifted by some constant. 

```py
import random

class SirenActivation(torch.nn.Module):
	def __init__(self, omega: float):
		super().__init__()
		self.fn    = random.choice([torch.sin, torch.cos])
		self.omega = torch.nn.Parameter(torch.tensor(omega))

	def forward(self, x):
		return self.fn(self.omega * x)
```

## Usage

```py
from sinusoidal_representation_networks import Siren
from sinusoidal_representation_networks.functions import get_coordinates

model = Siren(dimension=256, depth=3)

coordinates = get_coordinates(100, 100)

model(coordinates)
```


### Installation

Use PyPI: 

```bash
pip install sinusoidal-representation-networks
```



## Experiments

### Dimension/Depth

<table>
    <thead>
        <tr>
            <th>Dimension ↓ / Depth →</th>
            <th>1</th>
            <th>2</th>
            <th>3</th>
            <th>4</th>
            <th>5</th>
            <th>6</th>
            <th>7</th>
            <th>8</th>
            <th>9</th>
            <th>10</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <th>4</th>
            <td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/dog/webp/d0d70878-7c53-4a3c-9cb9-4b5f047cbd83.webp" /></td>
            <td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/dog/webp/64534d90-0c38-4893-bd94-c4657ce22962.webp" /></td>
            <td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/dog/webp/cecc9844-09fc-455a-bda5-b4a92b6b2ffa.webp" /></td>
            <td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/dog/webp/601f6cd1-e872-4f0b-85a1-55c72febd376.webp" /></td>
            <td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/dog/webp/3cd72426-eb4e-4167-a076-ac1280f118de.webp" /></td>
            <td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/dog/webp/91fc61a4-d117-4d29-8d64-adf65bbc3a31.webp" /></td>
            <td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/dog/webp/159af4ea-87e1-4734-a695-17d36eb235c4.webp" /></td>
            <td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/dog/webp/063d1cbe-e490-47c7-b991-aeac25479d28.webp" /></td>
            <td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/dog/webp/d3c88784-f1f6-4cb1-a7e2-cc73d997fedb.webp" /></td>
            <td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/dog/webp/b675ff4c-b115-4d7e-920d-e72b3b99f24c.webp" /></td>
        </tr>
        <tr>
            <th>8</th>
            <td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/dog/webp/37074d7a-7af3-4c93-bc8e-8614968c71ac.webp" /></td>
            <td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/dog/webp/61a2880f-ca2d-430b-9087-73cca3c52857.webp" /></td>
            <td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/dog/webp/ed273e12-fb5b-46fa-a38e-36c151e923a1.webp" /></td>
            <td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/dog/webp/68145d08-6ff5-4d5a-8646-46a21a8fa3bc.webp" /></td>
            <td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/dog/webp/2964beb1-c607-48df-acdc-1fe937364caa.webp" /></td>
            <td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/dog/webp/7f09f01e-09bb-4714-aa86-94aff7c47c8e.webp" /></td>
            <td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/dog/webp/67a9d494-46a0-48e7-8191-e6a95bbceb43.webp" /></td>
            <td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/dog/webp/ae979b55-dbfb-42a0-8ac6-d15f007e9003.webp" /></td>
            <td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/dog/webp/86fa0478-820a-4cee-ac15-7fce686e4b75.webp" /></td>
            <td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/dog/webp/585add21-cf4d-41bf-83fd-0cf6568db03d.webp" /></td>
        </tr>
        <tr>
            <th>16</th>
            <td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/dog/webp/f24135f2-b7e7-43cc-aee4-992688328fa9.webp" /></td>
            <td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/dog/webp/3cee3219-6883-4115-89e3-3b0975832348.webp" /></td>
            <td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/dog/webp/d9e4fb1f-9d8e-4596-89c5-6947d61da23c.webp" /></td>
            <td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/dog/webp/e4606dce-eac1-4c84-8171-6c067f14dfe9.webp" /></td>
            <td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/dog/webp/d397a413-b0e2-4911-ad2b-ce5fd6fb8d57.webp" /></td>
            <td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/dog/webp/0dee2c4d-a494-4d0e-b0f0-f1e052a6166f.webp" /></td>
            <td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/dog/webp/e1ef61ea-1f75-4833-940b-8a4fdde35643.webp" /></td>
            <td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/dog/webp/0f8f766e-ae62-463a-b50d-3542399fd40b.webp" /></td>
            <td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/dog/webp/0ebb000c-8346-461c-922b-97a8f036c5a7.webp" /></td>
            <td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/dog/webp/56b6f3c8-a39d-4cca-b178-ec69a86fc3e6.webp" /></td>
        </tr>
        <tr>
            <th>32</th>
            <td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/dog/webp/2770bdd3-3549-405b-95e1-afe0a6f3b86b.webp" /></td>
            <td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/dog/webp/2a07204c-f08f-4378-b54d-4b1feb73e5fe.webp" /></td>
            <td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/dog/webp/cb11342d-9821-43e8-84ee-c895519142cc.webp" /></td>
            <td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/dog/webp/ee761f32-cd85-4292-a0c1-f86913d37efd.webp" /></td>
            <td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/dog/webp/95a00b84-4150-4d3f-ae58-8d250fa8f3ce.webp" /></td>
            <td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/dog/webp/6e7ac1ee-302c-4597-ac22-a6755f4a7468.webp" /></td>
            <td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/dog/webp/216985a0-07e6-46da-9705-02149cbd71d9.webp" /></td>
            <td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/dog/webp/87d73642-2bc0-4e50-a8a8-4cf9163d7095.webp" /></td>
            <td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/dog/webp/a32d576a-01e3-40c9-8655-1e520ae01a2f.webp" /></td>
            <td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/dog/webp/14da0f95-e88d-4f78-836a-a82742d99b33.webp" /></td>
        </tr>
        <tr>
            <th>64</th>
            <td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/dog/webp/7e18c08f-32f1-40eb-85b2-9f6875fa0f13.webp" /></td>
            <td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/dog/webp/021e03e5-7c5d-4c03-9d24-de9d159ac051.webp" /></td>
            <td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/dog/webp/304ebf5e-e8ed-4fe3-9af9-0672dea01397.webp" /></td>
            <td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/dog/webp/ca7d72a3-d933-4b2c-bf72-8e82c50170ad.webp" /></td>
            <td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/dog/webp/39bef29a-0e8e-44e7-9d4d-3eccdc12bda0.webp" /></td>
            <td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/dog/webp/55022c32-23fa-43cd-ac80-1d6e0113e644.webp" /></td>
            <td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/dog/webp/fdb5f18b-ed80-420a-8f7a-f31284048fc7.webp" /></td>
            <td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/dog/webp/2e1bf6b6-98dc-42df-8df6-13c0c216ea7b.webp" /></td>
            <td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/dog/webp/7082af15-e4b9-4a23-bf68-3a07e7620dd7.webp" /></td>
            <td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/dog/webp/55fb9fce-1889-4590-a2e7-ecff6bc50334.webp" /></td>
        </tr>
        <tr>
            <th>128</th>
            <td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/dog/webp/d829e6d2-e00b-4c5b-966d-14c8b6f9d435.webp" /></td>
            <td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/dog/webp/6bf1a638-489f-419a-8876-144477208809.webp" /></td>
            <td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/dog/webp/66cf0dbc-71f9-4f86-a451-61876204fafd.webp" /></td>
            <td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/dog/webp/ce8f4cb1-16be-4816-bf49-ea8f5ac3fd0f.webp" /></td>
            <td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/dog/webp/2ef61521-e73a-47b3-9c82-63c0c36081ba.webp" /></td>
            <td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/dog/webp/546e2e4b-de2c-4177-a08f-03e04846b55a.webp" /></td>
            <td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/dog/webp/a446b33f-f40f-454f-8e24-58716ec7f764.webp" /></td>
            <td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/dog/webp/43948843-9f4e-48ff-9bf2-e37c649e3894.webp" /></td>
            <td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/dog/webp/8e51d819-4485-4617-994f-275c84057614.webp" /></td>
            <td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/dog/webp/4d4d8b55-38ac-4b00-a459-c0d8554e81b5.webp" /></td>
        </tr>
        <tr>
            <th>256</th>
            <td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/dog/webp/6d2eff6b-e874-46dc-9214-ef6f41064eeb.webp" /></td>
            <td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/dog/webp/82f26987-0389-42d8-a7a9-7121273be37d.webp" /></td>
            <td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/dog/webp/cbb8c7b7-9c43-4543-bfcb-7b243650d9bd.webp" /></td>
            <td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/dog/webp/bae1bc57-48cd-40e4-9d0f-0ae72030c053.webp" /></td>
            <td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/dog/webp/c23bfe34-77e0-4222-8a5b-b8eefa4030f0.webp" /></td>
            <td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/dog/webp/854a3536-50b7-4b15-ae8c-f82669582b1a.webp" /></td>
            <td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/dog/webp/afa2b178-5dbf-4b7f-974d-0f442046e7dc.webp" /></td>
            <td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/dog/webp/530077fa-385b-4c6b-beb7-4bf1e619e0d0.webp" /></td>
            <td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/dog/webp/128d1950-e947-4fc0-be21-572716389278.webp" /></td>
            <td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/dog/webp/d4cfac6f-262f-4f5f-a524-cf1f0d7325f5.webp" /></td>
        </tr>
        <tr>
            <th>512</th>
            <td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/dog/webp/802b0138-2494-4e64-b259-964f32b87c2d.webp" /></td>
            <td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/dog/webp/07932eba-b376-4f9c-87e1-b1b44526c2c2.webp" /></td>
            <td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/dog/webp/b4881f38-eb24-4489-a219-ae9e07d562ae.webp" /></td>
            <td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/dog/webp/0af14173-266e-46cc-af9f-87cc4e1b48d1.webp" /></td>
            <td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/dog/webp/c93a9e0f-9a6f-4aa5-8508-07e08eead8b4.webp" /></td>
            <td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/dog/webp/75e15f13-6bce-4679-81a1-620c5761b4d6.webp" /></td>
            <td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/dog/webp/2a56d6d5-3e81-494b-9e39-ab28a3027ce2.webp" /></td>
            <td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/dog/webp/64156fae-a67a-4938-839d-a95ced14d2d8.webp" /></td>
            <td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/dog/webp/8ebf721c-7869-4584-a1cd-94800e901d0e.webp" /></td>
            <td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/dog/webp/fd5b4206-15ad-4b4c-b941-a8c60408c404.webp" /></td>
        </tr>
    </tbody>
</table>



<table>
	<thead>
		<tr>
			<th>Dimension ↓ / Depth →</th>
			<th>1</th>
			<th>2</th>
			<th>3</th>
			<th>4</th>
			<th>5</th>
			<th>6</th>
			<th>7</th>
			<th>8</th>
			<th>9</th>
			<th>10</th>
		</tr>
	</thead>
	<tbody>
		<tr>
			<th>4</th>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/rabbit/webp/bc2af0bc-2694-420c-8cf3-4f9a687368e0.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/rabbit/webp/0400f179-86b8-48af-b04d-50a57f9e92d7.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/rabbit/webp/84cf5e17-fed2-4033-8299-5971decdd366.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/rabbit/webp/b879d8ba-2c2b-4d6e-be21-38dfdcb35fda.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/rabbit/webp/58421275-21b3-487c-82df-bec89fea0a3c.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/rabbit/webp/04eb1891-791c-49a8-a4e7-0459fa20c2d2.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/rabbit/webp/dc004379-f0ad-482b-9ec6-774e2af595b3.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/rabbit/webp/4d11884e-3df8-4536-813d-1dfc76c607b4.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/rabbit/webp/a9a8c705-b1a9-4767-bbce-03efdc4791f6.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/rabbit/webp/c1356d18-7e4e-4629-a9a8-7a6dff0e753d.webp" /></td>
		</tr>
		<tr>
			<th>8</th>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/rabbit/webp/02fe2007-88ca-4cf2-a68b-cedc4aada7ce.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/rabbit/webp/46380b16-c914-4043-9f5f-9bd8e716b6ac.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/rabbit/webp/16dbfae6-b0fd-4c56-8b95-db2152fecd50.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/rabbit/webp/4ff0832b-d570-40ba-9bfb-d6a954f54908.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/rabbit/webp/e19bccbd-54de-465c-8c66-2613676642d4.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/rabbit/webp/cca1b49b-316a-4924-b9c9-767864a052ba.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/rabbit/webp/a255c190-9919-44c3-a4af-37d2907b9619.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/rabbit/webp/8a725506-9b28-4be3-b858-6e5b37710578.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/rabbit/webp/cae154cd-6db3-41eb-ae84-b3aa783b3c95.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/rabbit/webp/adf9b3da-75ae-4e3e-bf2c-8e1a17377e67.webp" /></td>
		</tr>
		<tr>
			<th>16</th>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/rabbit/webp/07b862d4-680c-46af-9486-83f34889edcd.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/rabbit/webp/6ebab570-c8b4-40a2-a22f-4e79c22340fb.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/rabbit/webp/5bd8c17d-804d-4084-af43-81f055b7310f.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/rabbit/webp/5a45d176-30da-41ff-a5ec-e8b98e0b1999.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/rabbit/webp/0f3c2ce6-3c4c-426d-91d3-1f8ec7feb897.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/rabbit/webp/44efc27d-a642-4864-b519-234b8c6583e9.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/rabbit/webp/ae70b36d-e452-4d67-ad59-d8fc82ac0e90.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/rabbit/webp/464d8036-8eca-4dfc-b2b7-7e9d242d4be3.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/rabbit/webp/bae5dbc5-c4bd-40cf-80bf-0750b6dc4613.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/rabbit/webp/dd4c8fa6-adb0-4dd2-a111-9330cb39d94e.webp" /></td>
		</tr>
		<tr>
			<th>32</th>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/rabbit/webp/40a4ddf5-7452-4203-9bad-c30bab4ede8b.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/rabbit/webp/71f143dd-c5f2-4ed4-9e44-201bad2c532d.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/rabbit/webp/19d206d4-7c18-47a8-b530-783f3b8881c4.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/rabbit/webp/6dc5a1f9-b1b3-42a9-9b37-327de1288a10.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/rabbit/webp/f1d587b1-39ec-43d2-b9f7-ccf9af0ce1a3.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/rabbit/webp/6beded16-cdfc-4e46-b73c-b1a92d32826b.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/rabbit/webp/f0cc5b2c-fddd-4b2e-a3ea-58c8092dec33.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/rabbit/webp/93179835-40dc-442f-aab2-bcf8f6472be2.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/rabbit/webp/76b86b05-b4ad-4c46-8d5d-95308e264e83.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/rabbit/webp/9b68ad8c-9d37-45fc-87f9-f5930672d810.webp" /></td>
		</tr>
		<tr>
			<th>64</th>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/rabbit/webp/04506c03-9b60-4d56-8375-62cd7325cd4b.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/rabbit/webp/5a7d4106-e9c1-44a2-951e-3d5e773ee2e5.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/rabbit/webp/45823b3f-a4b4-4673-82a2-7fb0d6aa7ec1.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/rabbit/webp/f34e8491-4dfb-4e30-8701-ef1e1cc8cf97.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/rabbit/webp/130710b5-54b4-4c8c-b32b-5dbc600cb0aa.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/rabbit/webp/f46ae5af-a423-4393-86e2-78c37fe5cf86.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/rabbit/webp/96c76528-6887-455a-932a-6a3899ab2987.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/rabbit/webp/b708b8f9-5c03-4811-ba62-f14d817977bc.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/rabbit/webp/858c28c7-65f4-4eb4-802a-b0d7d6f9fd9e.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/rabbit/webp/1af69c20-0dfd-472a-8e9f-51c266a7ac4d.webp" /></td>
		</tr>
		<tr>
			<th>128</th>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/rabbit/webp/cb58f857-2a5d-459d-9e1a-93a6ba6d8ca7.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/rabbit/webp/06130269-5a62-47ec-851d-60289637f622.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/rabbit/webp/7c051bfa-8594-4007-af1d-3d0d860ab31e.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/rabbit/webp/27889286-705d-4504-8597-89df1ba3a1bc.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/rabbit/webp/53d2b33d-3d8a-42df-abeb-01a2a32d8e27.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/rabbit/webp/06ff62e6-e5e7-45fb-b133-c5147efec0bf.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/rabbit/webp/232775bd-1e8f-43f2-b78d-b9c4c9107d2c.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/rabbit/webp/4e5103be-effb-4819-ae1c-679eaa39e0ea.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/rabbit/webp/a8ce026f-fd4e-44ce-a174-bdb783071f9f.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/rabbit/webp/90ccde5c-4135-4d49-8fb0-f641b0106d7e.webp" /></td>
		</tr>
		<tr>
			<th>256</th>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/rabbit/webp/3d39804c-0bbe-4fd0-830d-77720e917e27.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/rabbit/webp/798bfc75-f46c-4f13-aecb-cfbe08019608.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/rabbit/webp/72edc935-feb2-465e-ad33-3ad081af88bb.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/rabbit/webp/da31f51b-cbca-45f3-8b89-44e4763654c5.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/rabbit/webp/9114b2f8-8d6d-40ac-bce3-3abae3b744d6.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/rabbit/webp/65b38cea-5eb5-4097-b391-5ed13b01f115.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/rabbit/webp/09afae64-a39e-4d9b-97ae-1396ff8b1f02.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/rabbit/webp/d51c48c1-6a0c-4c1d-b746-2accaecf0da6.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/rabbit/webp/5694a27e-4b11-4997-aef5-d1fd3eafc33c.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/rabbit/webp/5bd05b52-9ff8-4d9c-bcc6-658be5383316.webp" /></td>
		</tr>
		<tr>
			<th>512</th>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/rabbit/webp/4a2a67e2-d086-48f8-8717-baaa9848a9d6.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/rabbit/webp/6743d492-1a6d-41a5-8670-7b239239c63c.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/rabbit/webp/bcd251fe-cbf1-4ae7-af96-4b04703f268b.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/rabbit/webp/a38236bd-fda1-4816-b778-786c909fd13a.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/rabbit/webp/a586b88b-0830-4a10-975c-80519e8330bb.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/rabbit/webp/2740d159-3f4e-47f0-8209-c4e345c699d7.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/rabbit/webp/bdb1ad64-7999-4dee-8fdf-913c3113147b.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/rabbit/webp/bf8e1df4-fd8e-4088-9e0c-d370b8bb849d.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/rabbit/webp/114d014e-8413-476e-8bf0-2d124ed4a596.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/rabbit/webp/96603157-5dfb-4dae-8f19-7bfc11c682a0.webp" /></td>
		</tr>
	</tbody>
</table>

<table>
	<thead>
		<tr>
			<th>Dimension ↓ / Depth →</th>
			<th>1</th>
			<th>2</th>
			<th>3</th>
			<th>4</th>
			<th>5</th>
			<th>6</th>
			<th>7</th>
			<th>8</th>
			<th>9</th>
			<th>10</th>
		</tr>
	</thead>
	<tbody>
		<tr>
			<th>4</th>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/nature/webp/63f1c439-b4c9-44a9-a53e-649d887f4719.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/nature/webp/0afcd6f9-6bd8-4dff-bf00-dea492527d91.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/nature/webp/6e15c4af-4b74-47dc-a166-df1060bfcf6a.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/nature/webp/6c73dea7-1be9-431d-9dcf-893936c9a707.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/nature/webp/6fd25bbe-7a30-4ba2-ad5f-2f794b5d8d99.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/nature/webp/b6281e88-5d9d-40c8-8e73-68ce0c0e7425.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/nature/webp/609d09c2-9f9f-4436-a4d4-08d04f212628.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/nature/webp/82e44039-ddf4-46fa-849a-398517c668e5.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/nature/webp/937d1b6c-30ed-41de-b1b3-9902cbe510fd.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/nature/webp/46c60d0e-8aae-49fb-ba3c-775e90125c22.webp" /></td>
		</tr>
		<tr>
			<th>8</th>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/nature/webp/ffd2a84d-398d-4849-b5c5-572b6e71ef51.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/nature/webp/50ecd77d-6e17-44a1-84f5-45f666cde3d4.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/nature/webp/036531f5-e618-4f46-8766-20406d69203c.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/nature/webp/38427689-7799-4300-91b1-cc9a5861c8ec.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/nature/webp/38ebcdbf-b40c-4fdc-966d-5516365eae42.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/nature/webp/a1ca4348-93c1-4003-bb99-9c30c4f9894f.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/nature/webp/794f6e08-3e9a-4fe6-bb0a-0dddbb4f988c.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/nature/webp/ba7bf122-af20-471b-8015-0b9613e61aee.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/nature/webp/62b312e4-2015-4450-bc3d-c04cfe734abc.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/nature/webp/0b6d5b39-a50c-467c-b19a-9c710a10885d.webp" /></td>
		</tr>
		<tr>
			<th>16</th>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/nature/webp/9add3b53-e965-4d1b-825b-d71bb5d3d35e.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/nature/webp/a4bb78fe-e50b-463e-8298-e4fa164d00c9.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/nature/webp/e01733c5-a975-4462-adcc-79152948af06.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/nature/webp/9075f3a4-60f8-4712-9c3d-0d259a55a6cd.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/nature/webp/92e6b72b-6e5a-412b-acc0-c486956230cd.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/nature/webp/985c40a1-6684-4688-bcd4-df3142705ed3.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/nature/webp/a2bc70d8-74f9-473d-b81a-0cacb42e91d8.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/nature/webp/6b999669-b2e5-4bc9-9794-4faa9fbda2e2.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/nature/webp/edaca06e-7d06-49d8-bb07-37f3eb38e6e5.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/nature/webp/b7e7884d-7b81-4c19-b6d5-c7f83e5848ad.webp" /></td>
		</tr>
		<tr>
			<th>32</th>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/nature/webp/6ea0797f-082e-429b-ae6b-ded79c590b41.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/nature/webp/9086c43a-4287-47b0-890f-949df714e308.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/nature/webp/d048b607-f372-434c-86ec-9a0fadbc497e.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/nature/webp/3ce19c4a-ca05-4422-af13-99a981f57aa9.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/nature/webp/4c6ffbfc-cb13-4e2c-ad73-5eb0ebaeaf62.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/nature/webp/14a12d0f-4175-4d62-bc8b-6bee73a17c6c.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/nature/webp/bc57dd00-cfc1-4c15-9934-1bf4aaf0d3d7.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/nature/webp/5b77e586-7205-4be1-9aed-c2c815d9563a.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/nature/webp/450ac63f-aa04-4534-9039-b264160e2a2e.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/nature/webp/af97d9cb-f715-4c31-9185-89edd848ef1e.webp" /></td>
		</tr>
		<tr>
			<th>64</th>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/nature/webp/8106f1b8-8e4d-4c15-b48a-974784846fa4.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/nature/webp/dd23c569-d932-4a0a-a416-4043e64dde23.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/nature/webp/c29a3bcf-f66c-4daa-9fb7-3ae999ac7cc1.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/nature/webp/1d4a1392-c477-4851-a09e-faf8877e068d.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/nature/webp/d322101d-0158-4c86-8fa6-c236a572ecff.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/nature/webp/97aa86fe-2cb2-4b82-a931-b41bb82a40b0.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/nature/webp/41e0504c-aef2-4e44-a8c3-f8a8d56815a2.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/nature/webp/be807f26-0e0e-4a76-b8d4-8574d86bdeac.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/nature/webp/443aa326-04c9-4397-92c9-01442be7504c.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/nature/webp/6ca2125c-a842-487f-a23e-5300f75dc9ce.webp" /></td>
		</tr>
		<tr>
			<th>128</th>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/nature/webp/9010f665-fe2c-4b04-bc82-ba2287d2de46.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/nature/webp/0785c540-68e2-42d9-bcbb-95c26be49861.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/nature/webp/cc8cf587-3039-4d40-a6ee-62b28b9cc130.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/nature/webp/5adbb459-89ca-4241-8fd9-54d6b729008b.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/nature/webp/46b8634e-10af-407f-a482-d3293a3ff0db.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/nature/webp/1c01fb65-e8be-432d-b657-ba172968c0b3.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/nature/webp/cad6b723-314d-4f8e-b1a0-f792795304af.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/nature/webp/9a950fae-04e8-4dc1-830c-a19013fb7c2c.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/nature/webp/28d0f304-7964-4326-a9c1-66a6a48ec8b1.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/nature/webp/42e7b28f-15fd-4b1c-8519-59fefb14f9dc.webp" /></td>
		</tr>
		<tr>
			<th>256</th>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/nature/webp/c2723fd4-9c10-4894-ac71-629fb284a0fc.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/nature/webp/0921d14f-d085-4cc6-bcb0-9ba0200c8ca9.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/nature/webp/85639c0a-f556-45f1-945c-3f70de145557.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/nature/webp/c6cdb7af-acc5-44ce-95d7-fab6e48e16cc.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/nature/webp/2269bca9-f062-474a-9ec3-bcb294caebc0.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/nature/webp/62f0406d-db09-4d0c-a87c-67f5df77ef0d.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/nature/webp/a501d576-2232-4ec3-ac30-3dbad08855f8.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/nature/webp/e6a5ec04-8eed-4ad0-95a8-dd3bad642222.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/nature/webp/924e63a2-42e7-464e-b51e-54524132a30a.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/nature/webp/9085959e-1513-426a-83b1-ef383e3c5a0e.webp" /></td>
		</tr>
		<tr>
			<th>512</th>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/nature/webp/801c988e-c682-4bf3-9d69-e6c7a9c1261f.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/nature/webp/1e99c186-aa1c-44f2-b67a-5a34bf177b0e.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/nature/webp/c70c1bd7-b3f9-4e43-914a-1f56c35dde3a.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/nature/webp/ccdc552a-f4f0-42c0-90be-21e91859ec61.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/nature/webp/3b51bf8a-0e63-40b0-a104-b8d99b9039df.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/nature/webp/893e9d57-9a0c-4074-a30e-d48f103c0eb6.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/nature/webp/2c864086-7607-43d8-ab72-72e9cf673330.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/nature/webp/ab2cc899-9327-4952-805f-b034f2032e2a.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/nature/webp/352479ac-6a6f-4413-b32b-d561c9db5dda.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/nature/webp/102522e9-b9d6-4fd6-8042-50234171ff74.webp" /></td>
		</tr>
	</tbody>
</table>

### Omega

In this repository's experiments we used a learnable omega and changed the initial omega values for capture the difference: 

```py
omega = torch.nn.Parameter(torch.tensor(initial_omega))
```

<table>
	<thead>
		<tr>
			<th></th>
			<th>1.0</th>
			<th>5.0</th>
			<th>10.0</th>
			<th>20.0</th>
			<th>30.0</th>
			<th>50.0</th>
			<th>100.0</th>
			<th>150.0</th>
		</tr>
	</thead>
	<tbody>
		<tr>
			<th>Dog</th>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/omega/webp/target-dog_loss-0.0018736320780590177_dimension-256_depth-3_omega-1.0.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/omega/webp/target-dog_loss-0.0010113067692145705_dimension-256_depth-3_omega-5.0.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/omega/webp/target-dog_loss-0.00041115746716968715_dimension-256_depth-3_omega-10.0.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/omega/webp/target-dog_loss-2.4936478439485654e-05_dimension-256_depth-3_omega-20.0.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/omega/webp/target-dog_loss-7.125861884560436e-05_dimension-256_depth-3_omega-30.0.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/omega/webp/target-dog_loss-0.0002657045843079686_dimension-256_depth-3_omega-50.0.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/omega/webp/target-dog_loss-0.015615563839673996_dimension-256_depth-3_omega-100.0.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/omega/webp/target-dog_loss-0.015671702101826668_dimension-256_depth-3_omega-150.0.webp" /></td>
		</tr>
		<tr>
			<th>Nature</th>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/omega/webp/target-nature_loss-0.003345431061461568_dimension-256_depth-3_omega-1.0.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/omega/webp/target-nature_loss-0.0019172022584825754_dimension-256_depth-3_omega-5.0.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/omega/webp/target-nature_loss-0.00048054056242108345_dimension-256_depth-3_omega-10.0.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/omega/webp/target-nature_loss-5.117086402606219e-05_dimension-256_depth-3_omega-20.0.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/omega/webp/target-nature_loss-3.3907315810211e-05_dimension-256_depth-3_omega-30.0.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/omega/webp/target-nature_loss-6.849603960290551e-05_dimension-256_depth-3_omega-50.0.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/omega/webp/target-nature_loss-0.025794539600610733_dimension-256_depth-3_omega-100.0.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/omega/webp/target-nature_loss-0.025236768648028374_dimension-256_depth-3_omega-150.0.webp" /></td>
		</tr>
		<tr>
			<th>Nature</th>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/omega/webp/target-rabbit_loss-0.0007479982450604439_dimension-256_depth-3_omega-1.0.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/omega/webp/target-rabbit_loss-0.0003561719204299152_dimension-256_depth-3_omega-5.0.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/omega/webp/target-rabbit_loss-7.377627480309457e-05_dimension-256_depth-3_omega-10.0.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/omega/webp/target-rabbit_loss-1.638699723116588e-05_dimension-256_depth-3_omega-20.0.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/omega/webp/target-rabbit_loss-1.8889386410592124e-05_dimension-256_depth-3_omega-30.0.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/omega/webp/target-rabbit_loss-0.0008376925834454596_dimension-256_depth-3_omega-50.0.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/omega/webp/target-rabbit_loss-0.020806889981031418_dimension-256_depth-3_omega-100.0.webp" /></td>
			<td><img src="https://github.com/tahashieenavaz/sinusoidal-representation-networks/blob/main/art/omega/webp/target-rabbit_loss-0.020805658772587776_dimension-256_depth-3_omega-150.0.webp" /></td>
		</tr>
	</tbody>

</table>
