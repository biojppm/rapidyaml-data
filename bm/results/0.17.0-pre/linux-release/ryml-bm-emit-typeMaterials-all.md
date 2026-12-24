## emit benchmark: typeMaterials

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-typeMaterials-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-typeMaterials-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: typeMaterials

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-typeMaterials-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-typeMaterials-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-typeMaterials: MB/s](./ryml-bm-emit-typeMaterials-all-mega_bytes_per_second.png)](./ryml-bm-emit-typeMaterials-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-typeMaterials: CPU time](./ryml-bm-emit-typeMaterials-all-cpu_time_ms.png)](./ryml-bm-emit-typeMaterials-all-cpu_time_ms.png)

```
+-------------------------------------------------------------------------------------------------------------+
|                                        emit benchmark: typeMaterials                                        |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       |  490.98 |  71.79x | 7079.08% |          4.08 |       0.01x |     -98.61% |
| ryml_yaml_ievt_str               |  500.34 |  73.16x | 7215.85% |          4.00 |       0.01x |     -98.63% |
| ryml_yaml_ievt_ostream           |  248.91 |  36.39x | 3539.47% |          8.04 |       0.03x |     -97.25% |
| ryml_yaml_ievt_ofstream          |  223.85 |  32.73x | 3173.16% |          8.94 |       0.03x |     -96.94% |
| ryml_yaml_ievt_file              |  271.72 |  39.73x | 3872.99% |          7.37 |       0.03x |     -97.48% |
| ryml_yaml_ievt_str_file          |  475.86 |  69.58x | 6858.01% |          4.21 |       0.01x |     -98.56% |
| ryml_yaml_tree_str_reserve       |  508.11 |  74.30x | 7329.53% |          3.94 |       0.01x |     -98.65% |
| ryml_yaml_tree_str               |  520.07 |  76.04x | 7504.39% |          3.85 |       0.01x |     -98.68% |
| ryml_yaml_tree_ostream           |  246.97 |  36.11x | 3511.18% |          8.10 |       0.03x |     -97.23% |
| ryml_yaml_tree_ofstream          |  228.45 |  33.40x | 3240.42% |          8.76 |       0.03x |     -97.01% |
| ryml_yaml_tree_file              |  281.60 |  41.18x | 4017.52% |          7.11 |       0.02x |     -97.57% |
| ryml_yaml_tree_str_file          |  495.92 |  72.51x | 7151.24% |          4.04 |       0.01x |     -98.62% |
| ryml_yaml_ievt_nosty_str_reserve |  496.90 |  72.66x | 7165.57% |          4.03 |       0.01x |     -98.62% |
| ryml_yaml_ievt_nosty_str         |  316.74 |  46.31x | 4531.26% |          6.32 |       0.02x |     -97.84% |
| ryml_yaml_ievt_nosty_ostream     |  196.11 |  28.68x | 2767.51% |         10.21 |       0.03x |     -96.51% |
| ryml_yaml_ievt_nosty_ofstream    |  179.21 |  26.20x | 2520.32% |         11.17 |       0.04x |     -96.18% |
| ryml_yaml_ievt_nosty_file        |  205.42 |  30.04x | 2903.67% |          9.74 |       0.03x |     -96.67% |
| ryml_yaml_ievt_nosty_str_file    |  313.99 |  45.91x | 4491.04% |          6.37 |       0.02x |     -97.82% |
| ryml_yaml_tree_nosty_str_reserve |  501.28 |  73.30x | 7229.68% |          3.99 |       0.01x |     -98.64% |
| ryml_yaml_tree_nosty_str         |  337.23 |  49.31x | 4830.91% |          5.94 |       0.02x |     -97.97% |
| ryml_yaml_tree_nosty_ostream     |  198.61 |  29.04x | 2804.04% |         10.08 |       0.03x |     -96.56% |
| ryml_yaml_tree_nosty_ofstream    |  180.07 |  26.33x | 2532.94% |         11.12 |       0.04x |     -96.20% |
| ryml_yaml_tree_nosty_file        |  218.52 |  31.95x | 3095.20% |          9.16 |       0.03x |     -96.87% |
| ryml_yaml_tree_nosty_str_file    |  323.61 |  47.32x | 4631.80% |          6.19 |       0.02x |     -97.89% |
| fyaml_str_reserve                |   43.99 |   6.43x |  543.19% |         45.50 |       0.16x |     -84.45% |
| fyaml_str                        |   43.51 |   6.36x |  536.27% |         46.00 |       0.16x |     -84.28% |
| fyaml_ostream                    |   40.06 |   5.86x |  485.73% |         49.97 |       0.17x |     -82.93% |
| yamlcpp_                         |    6.84 |   1.00x |    0.00% |        292.67 |       1.00x |       0.00% |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

