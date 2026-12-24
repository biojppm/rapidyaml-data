## emit benchmark: scalar_block_literal_multiline

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-scalar_block_literal_multiline-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-scalar_block_literal_multiline-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: scalar_block_literal_multiline

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-scalar_block_literal_multiline-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-scalar_block_literal_multiline-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-scalar_block_literal_multiline: MB/s](./ryml-bm-emit-scalar_block_literal_multiline-all-mega_bytes_per_second.png)](./ryml-bm-emit-scalar_block_literal_multiline-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-scalar_block_literal_multiline: CPU time](./ryml-bm-emit-scalar_block_literal_multiline-all-cpu_time_ms.png)](./ryml-bm-emit-scalar_block_literal_multiline-all-cpu_time_ms.png)

```
+-------------------------------------------------------------------------------------------------------------+
|                                emit benchmark: scalar_block_literal_multiline                               |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       | 1514.44 |  48.17x | 4717.47% |          0.05 |       0.02x |     -97.92% |
| ryml_yaml_ievt_str               | 1665.07 |  52.97x | 5196.64% |          0.04 |       0.02x |     -98.11% |
| ryml_yaml_ievt_ostream           | 1470.13 |  46.77x | 4576.52% |          0.05 |       0.02x |     -97.86% |
| ryml_yaml_ievt_ofstream          | 1264.11 |  40.21x | 3921.16% |          0.06 |       0.02x |     -97.51% |
| ryml_yaml_ievt_file              | 1443.02 |  45.90x | 4490.27% |          0.05 |       0.02x |     -97.82% |
| ryml_yaml_ievt_str_file          | 1542.25 |  49.06x | 4805.95% |          0.05 |       0.02x |     -97.96% |
| ryml_yaml_tree_str_reserve       | 1591.96 |  50.64x | 4964.08% |          0.05 |       0.02x |     -98.03% |
| ryml_yaml_tree_str               | 1669.54 |  53.11x | 5210.85% |          0.04 |       0.02x |     -98.12% |
| ryml_yaml_tree_ostream           | 1479.71 |  47.07x | 4606.99% |          0.05 |       0.02x |     -97.88% |
| ryml_yaml_tree_ofstream          | 1261.82 |  40.14x | 3913.88% |          0.06 |       0.02x |     -97.51% |
| ryml_yaml_tree_file              | 1437.06 |  45.71x | 4471.32% |          0.05 |       0.02x |     -97.81% |
| ryml_yaml_tree_str_file          | 1549.81 |  49.30x | 4829.98% |          0.05 |       0.02x |     -97.97% |
| ryml_yaml_ievt_nosty_str_reserve | 1542.23 |  49.06x | 4805.87% |          0.05 |       0.02x |     -97.96% |
| ryml_yaml_ievt_nosty_str         |  569.22 |  18.11x | 1710.70% |          0.13 |       0.06x |     -94.48% |
| ryml_yaml_ievt_nosty_ostream     |  429.08 |  13.65x | 1264.91% |          0.17 |       0.07x |     -92.67% |
| ryml_yaml_ievt_nosty_ofstream    |  402.91 |  12.82x | 1181.67% |          0.18 |       0.08x |     -92.20% |
| ryml_yaml_ievt_nosty_file        |  427.77 |  13.61x | 1260.74% |          0.17 |       0.07x |     -92.65% |
| ryml_yaml_ievt_nosty_str_file    |  552.60 |  17.58x | 1657.84% |          0.13 |       0.06x |     -94.31% |
| ryml_yaml_tree_nosty_str_reserve | 1587.86 |  50.51x | 4951.01% |          0.05 |       0.02x |     -98.02% |
| ryml_yaml_tree_nosty_str         |  511.84 |  16.28x | 1528.18% |          0.14 |       0.06x |     -93.86% |
| ryml_yaml_tree_nosty_ostream     |  468.67 |  14.91x | 1390.87% |          0.15 |       0.07x |     -93.29% |
| ryml_yaml_tree_nosty_ofstream    |  442.13 |  14.06x | 1306.44% |          0.16 |       0.07x |     -92.89% |
| ryml_yaml_tree_nosty_file        |  467.65 |  14.88x | 1387.62% |          0.16 |       0.07x |     -93.28% |
| ryml_yaml_tree_nosty_str_file    |  497.78 |  15.83x | 1483.46% |          0.15 |       0.06x |     -93.68% |
| fyaml_str_reserve                |   53.48 |   1.70x |   70.14% |          1.36 |       0.59x |     -41.22% |
| fyaml_str                        |   53.65 |   1.71x |   70.67% |          1.35 |       0.59x |     -41.41% |
| fyaml_ostream                    |   53.07 |   1.69x |   68.81% |          1.37 |       0.59x |     -40.76% |
| yamlcpp_                         |   31.44 |   1.00x |    0.00% |          2.31 |       1.00x |       0.00% |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

