## emit benchmark: blueprints

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-blueprints-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-blueprints-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: blueprints

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-blueprints-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-blueprints-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-blueprints: MB/s](./ryml-bm-emit-blueprints-all-mega_bytes_per_second.png)](./ryml-bm-emit-blueprints-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-blueprints: CPU time](./ryml-bm-emit-blueprints-all-cpu_time_ms.png)](./ryml-bm-emit-blueprints-all-cpu_time_ms.png)

```
+-------------------------------------------------------------------------------------------------------------+
|                                          emit benchmark: blueprints                                         |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       |  673.51 |  65.99x | 6498.84% |          7.79 |       0.02x |     -98.48% |
| ryml_yaml_ievt_str               |  717.28 |  70.28x | 6927.71% |          7.31 |       0.01x |     -98.58% |
| ryml_yaml_ievt_ostream           |  290.29 |  28.44x | 2744.17% |         18.07 |       0.04x |     -96.48% |
| ryml_yaml_ievt_ofstream          |  266.80 |  26.14x | 2514.05% |         19.66 |       0.04x |     -96.17% |
| ryml_yaml_ievt_file              |  336.40 |  32.96x | 3195.98% |         15.60 |       0.03x |     -96.97% |
| ryml_yaml_ievt_str_file          |  679.52 |  66.58x | 6557.75% |          7.72 |       0.02x |     -98.50% |
| ryml_yaml_tree_str_reserve       |  676.38 |  66.27x | 6526.94% |          7.76 |       0.02x |     -98.49% |
| ryml_yaml_tree_str               |  698.05 |  68.39x | 6739.29% |          7.52 |       0.01x |     -98.54% |
| ryml_yaml_tree_ostream           |  288.72 |  28.29x | 2728.80% |         18.17 |       0.04x |     -96.46% |
| ryml_yaml_tree_ofstream          |  271.04 |  26.56x | 2555.57% |         19.36 |       0.04x |     -96.23% |
| ryml_yaml_tree_file              |  353.15 |  34.60x | 3360.08% |         14.86 |       0.03x |     -97.11% |
| ryml_yaml_tree_str_file          |  644.38 |  63.13x | 6213.45% |          8.14 |       0.02x |     -98.42% |
| ryml_yaml_ievt_nosty_str_reserve |  680.77 |  66.70x | 6569.95% |          7.71 |       0.01x |     -98.50% |
| ryml_yaml_ievt_nosty_str         |  474.54 |  46.49x | 4549.43% |         11.06 |       0.02x |     -97.85% |
| ryml_yaml_ievt_nosty_ostream     |  241.38 |  23.65x | 2264.95% |         21.73 |       0.04x |     -95.77% |
| ryml_yaml_ievt_nosty_ofstream    |  224.33 |  21.98x | 2097.87% |         23.39 |       0.05x |     -95.45% |
| ryml_yaml_ievt_nosty_file        |  272.09 |  26.66x | 2565.87% |         19.28 |       0.04x |     -96.25% |
| ryml_yaml_ievt_nosty_str_file    |  456.86 |  44.76x | 4376.18% |         11.48 |       0.02x |     -97.77% |
| ryml_yaml_tree_nosty_str_reserve |  678.87 |  66.51x | 6551.38% |          7.73 |       0.02x |     -98.50% |
| ryml_yaml_tree_nosty_str         |  487.79 |  47.79x | 4679.25% |         10.76 |       0.02x |     -97.91% |
| ryml_yaml_tree_nosty_ostream     |  248.30 |  24.33x | 2332.77% |         21.13 |       0.04x |     -95.89% |
| ryml_yaml_tree_nosty_ofstream    |  232.24 |  22.75x | 2175.46% |         22.59 |       0.04x |     -95.61% |
| ryml_yaml_tree_nosty_file        |  288.40 |  28.26x | 2725.69% |         18.19 |       0.04x |     -96.46% |
| ryml_yaml_tree_nosty_str_file    |  466.67 |  45.72x | 4472.27% |         11.24 |       0.02x |     -97.81% |
| fyaml_str_reserve                |   57.44 |   5.63x |  462.79% |         91.33 |       0.18x |     -82.23% |
| fyaml_str                        |   57.01 |   5.59x |  458.56% |         92.02 |       0.18x |     -82.10% |
| fyaml_ostream                    |   51.20 |   5.02x |  401.68% |        102.46 |       0.20x |     -80.07% |
| yamlcpp_                         |   10.21 |   1.00x |    0.00% |        514.02 |       1.00x |       0.00% |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

