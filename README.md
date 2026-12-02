# SIREN (Sinusoidal Representation Network) Experiments

We will try to over-fit neural networks on the following images.

<table>
    <thead>
        <tr>
            <td>Dog</td>
            <td>Nature</td>
            <td>Rabbit</td>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td>
                <img src="./art/original/dog.jpg" />
            </td>
            <td>
                <img src="./art/original/nature.jpg" />
            </td>
            <td>
                <img src="./art/original/rabbit.jpg" />
            </td>
        </tr>
    </tbody>
</table>

## Results

<table>
    <thead>
        <tr>
            <th>
                <sub>Dimension ↓</sub> / <sup>Depth →</sup>
            </th>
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
            <td><img src="./art/dog/webp/d0d70878-7c53-4a3c-9cb9-4b5f047cbd83.webp" /></td>
            <td><img src="./art/dog/webp/64534d90-0c38-4893-bd94-c4657ce22962.webp" /></td>
            <td><img src="./art/dog/webp/cecc9844-09fc-455a-bda5-b4a92b6b2ffa.webp" /></td>
            <td><img src="./art/dog/webp/601f6cd1-e872-4f0b-85a1-55c72febd376.webp" /></td>
            <td><img src="./art/dog/webp/3cd72426-eb4e-4167-a076-ac1280f118de.webp" /></td>
            <td><img src="./art/dog/webp/91fc61a4-d117-4d29-8d64-adf65bbc3a31.webp" /></td>
            <td><img src="./art/dog/webp/159af4ea-87e1-4734-a695-17d36eb235c4.webp" /></td>
            <td><img src="./art/dog/webp/063d1cbe-e490-47c7-b991-aeac25479d28.webp" /></td>
            <td><img src="./art/dog/webp/d3c88784-f1f6-4cb1-a7e2-cc73d997fedb.webp" /></td>
            <td><img src="./art/dog/webp/b675ff4c-b115-4d7e-920d-e72b3b99f24c.webp" /></td>
        </tr>
        <tr>
            <th>8</th>
            <td><img src="./art/dog/webp/37074d7a-7af3-4c93-bc8e-8614968c71ac.webp" /></td>
            <td><img src="./art/dog/webp/61a2880f-ca2d-430b-9087-73cca3c52857.webp" /></td>
            <td><img src="./art/dog/webp/ed273e12-fb5b-46fa-a38e-36c151e923a1.webp" /></td>
            <td><img src="./art/dog/webp/68145d08-6ff5-4d5a-8646-46a21a8fa3bc.webp" /></td>
            <td><img src="./art/dog/webp/2964beb1-c607-48df-acdc-1fe937364caa.webp" /></td>
            <td><img src="./art/dog/webp/7f09f01e-09bb-4714-aa86-94aff7c47c8e.webp" /></td>
            <td><img src="./art/dog/webp/67a9d494-46a0-48e7-8191-e6a95bbceb43.webp" /></td>
            <td><img src="./art/dog/webp/ae979b55-dbfb-42a0-8ac6-d15f007e9003.webp" /></td>
            <td><img src="./art/dog/webp/86fa0478-820a-4cee-ac15-7fce686e4b75.webp" /></td>
            <td><img src="./art/dog/webp/585add21-cf4d-41bf-83fd-0cf6568db03d.webp" /></td>
        </tr>
        <tr>
            <th>16</th>
            <td><img src="./art/dog/webp/f24135f2-b7e7-43cc-aee4-992688328fa9.webp" /></td>
            <td><img src="./art/dog/webp/3cee3219-6883-4115-89e3-3b0975832348.webp" /></td>
            <td><img src="./art/dog/webp/d9e4fb1f-9d8e-4596-89c5-6947d61da23c.webp" /></td>
            <td><img src="./art/dog/webp/e4606dce-eac1-4c84-8171-6c067f14dfe9.webp" /></td>
            <td><img src="./art/dog/webp/d397a413-b0e2-4911-ad2b-ce5fd6fb8d57.webp" /></td>
            <td><img src="./art/dog/webp/0dee2c4d-a494-4d0e-b0f0-f1e052a6166f.webp" /></td>
            <td><img src="./art/dog/webp/e1ef61ea-1f75-4833-940b-8a4fdde35643.webp" /></td>
            <td><img src="./art/dog/webp/0f8f766e-ae62-463a-b50d-3542399fd40b.webp" /></td>
            <td><img src="./art/dog/webp/0ebb000c-8346-461c-922b-97a8f036c5a7.webp" /></td>
            <td><img src="./art/dog/webp/56b6f3c8-a39d-4cca-b178-ec69a86fc3e6.webp" /></td>
        </tr>
        <tr>
            <th>32</th>
            <td><img src="./art/dog/webp/2770bdd3-3549-405b-95e1-afe0a6f3b86b.webp" /></td>
            <td><img src="./art/dog/webp/2a07204c-f08f-4378-b54d-4b1feb73e5fe.webp" /></td>
            <td><img src="./art/dog/webp/cb11342d-9821-43e8-84ee-c895519142cc.webp" /></td>
            <td><img src="./art/dog/webp/ee761f32-cd85-4292-a0c1-f86913d37efd.webp" /></td>
            <td><img src="./art/dog/webp/95a00b84-4150-4d3f-ae58-8d250fa8f3ce.webp" /></td>
            <td><img src="./art/dog/webp/6e7ac1ee-302c-4597-ac22-a6755f4a7468.webp" /></td>
            <td><img src="./art/dog/webp/216985a0-07e6-46da-9705-02149cbd71d9.webp" /></td>
            <td><img src="./art/dog/webp/87d73642-2bc0-4e50-a8a8-4cf9163d7095.webp" /></td>
            <td><img src="./art/dog/webp/a32d576a-01e3-40c9-8655-1e520ae01a2f.webp" /></td>
            <td><img src="./art/dog/webp/14da0f95-e88d-4f78-836a-a82742d99b33.webp" /></td>
        </tr>
        <tr>
            <th>64</th>
            <td><img src="./art/dog/webp/7e18c08f-32f1-40eb-85b2-9f6875fa0f13.webp" /></td>
            <td><img src="./art/dog/webp/021e03e5-7c5d-4c03-9d24-de9d159ac051.webp" /></td>
            <td><img src="./art/dog/webp/304ebf5e-e8ed-4fe3-9af9-0672dea01397.webp" /></td>
            <td><img src="./art/dog/webp/ca7d72a3-d933-4b2c-bf72-8e82c50170ad.webp" /></td>
            <td><img src="./art/dog/webp/39bef29a-0e8e-44e7-9d4d-3eccdc12bda0.webp" /></td>
            <td><img src="./art/dog/webp/55022c32-23fa-43cd-ac80-1d6e0113e644.webp" /></td>
            <td><img src="./art/dog/webp/fdb5f18b-ed80-420a-8f7a-f31284048fc7.webp" /></td>
            <td><img src="./art/dog/webp/2e1bf6b6-98dc-42df-8df6-13c0c216ea7b.webp" /></td>
            <td><img src="./art/dog/webp/7082af15-e4b9-4a23-bf68-3a07e7620dd7.webp" /></td>
            <td><img src="./art/dog/webp/55fb9fce-1889-4590-a2e7-ecff6bc50334.webp" /></td>
        </tr>
        <tr>
            <th>128</th>
            <td><img src="./art/dog/webp/d829e6d2-e00b-4c5b-966d-14c8b6f9d435.webp" /></td>
            <td><img src="./art/dog/webp/6bf1a638-489f-419a-8876-144477208809.webp" /></td>
            <td><img src="./art/dog/webp/66cf0dbc-71f9-4f86-a451-61876204fafd.webp" /></td>
            <td><img src="./art/dog/webp/ce8f4cb1-16be-4816-bf49-ea8f5ac3fd0f.webp" /></td>
            <td><img src="./art/dog/webp/2ef61521-e73a-47b3-9c82-63c0c36081ba.webp" /></td>
            <td><img src="./art/dog/webp/546e2e4b-de2c-4177-a08f-03e04846b55a.webp" /></td>
            <td><img src="./art/dog/webp/a446b33f-f40f-454f-8e24-58716ec7f764.webp" /></td>
            <td><img src="./art/dog/webp/43948843-9f4e-48ff-9bf2-e37c649e3894.webp" /></td>
            <td><img src="./art/dog/webp/8e51d819-4485-4617-994f-275c84057614.webp" /></td>
            <td><img src="./art/dog/webp/4d4d8b55-38ac-4b00-a459-c0d8554e81b5.webp" /></td>
        </tr>
        <tr>
            <th>256</th>
            <td><img src="./art/dog/webp/6d2eff6b-e874-46dc-9214-ef6f41064eeb.webp" /></td>
            <td><img src="./art/dog/webp/82f26987-0389-42d8-a7a9-7121273be37d.webp" /></td>
            <td><img src="./art/dog/webp/cbb8c7b7-9c43-4543-bfcb-7b243650d9bd.webp" /></td>
            <td><img src="./art/dog/webp/bae1bc57-48cd-40e4-9d0f-0ae72030c053.webp" /></td>
            <td><img src="./art/dog/webp/c23bfe34-77e0-4222-8a5b-b8eefa4030f0.webp" /></td>
            <td><img src="./art/dog/webp/854a3536-50b7-4b15-ae8c-f82669582b1a.webp" /></td>
            <td><img src="./art/dog/webp/afa2b178-5dbf-4b7f-974d-0f442046e7dc.webp" /></td>
            <td><img src="./art/dog/webp/530077fa-385b-4c6b-beb7-4bf1e619e0d0.webp" /></td>
            <td><img src="./art/dog/webp/128d1950-e947-4fc0-be21-572716389278.webp" /></td>
            <td><img src="./art/dog/webp/d4cfac6f-262f-4f5f-a524-cf1f0d7325f5.webp" /></td>
        </tr>
        <tr>
            <th>512</th>
            <td><img src="./art/dog/webp/802b0138-2494-4e64-b259-964f32b87c2d.webp" /></td>
            <td><img src="./art/dog/webp/07932eba-b376-4f9c-87e1-b1b44526c2c2.webp" /></td>
            <td><img src="./art/dog/webp/b4881f38-eb24-4489-a219-ae9e07d562ae.webp" /></td>
            <td><img src="./art/dog/webp/0af14173-266e-46cc-af9f-87cc4e1b48d1.webp" /></td>
            <td><img src="./art/dog/webp/c93a9e0f-9a6f-4aa5-8508-07e08eead8b4.webp" /></td>
            <td><img src="./art/dog/webp/75e15f13-6bce-4679-81a1-620c5761b4d6.webp" /></td>
            <td><img src="./art/dog/webp/2a56d6d5-3e81-494b-9e39-ab28a3027ce2.webp" /></td>
            <td><img src="./art/dog/webp/64156fae-a67a-4938-839d-a95ced14d2d8.webp" /></td>
            <td><img src="./art/dog/webp/8ebf721c-7869-4584-a1cd-94800e901d0e.webp" /></td>
            <td><img src="./art/dog/webp/fd5b4206-15ad-4b4c-b941-a8c60408c404.webp" /></td>
        </tr>
    </tbody>
</table>
