## emit benchmark: invPositions

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-invPositions-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-invPositions-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: invPositions

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-invPositions-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-invPositions-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-invPositions: MB/s](./ryml-bm-emit-invPositions-all-mega_bytes_per_second.png)](./ryml-bm-emit-invPositions-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-invPositions: CPU time](./ryml-bm-emit-invPositions-all-cpu_time_ms.png)](./ryml-bm-emit-invPositions-all-cpu_time_ms.png)

```
+-------------------------------------------------------------------------------------------------------------+
|                                         emit benchmark: invPositions                                        |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       |  573.89 |  79.28x | 7827.51% |         77.81 |       0.01x |     -98.74% |
| ryml_yaml_ievt_str               |  592.05 |  81.78x | 8078.32% |         75.42 |       0.01x |     -98.78% |
| ryml_yaml_ievt_ostream           |  309.91 |  42.81x | 4180.95% |        144.09 |       0.02x |     -97.66% |
| ryml_yaml_ievt_ofstream          |  291.10 |  40.21x | 3921.13% |        153.40 |       0.02x |     -97.51% |
| ryml_yaml_ievt_file              |  327.43 |  45.23x | 4423.02% |        136.38 |       0.02x |     -97.79% |
| ryml_yaml_ievt_str_file          |  545.08 |  75.30x | 7429.54% |         81.92 |       0.01x |     -98.67% |
| ryml_yaml_tree_str_reserve       |  608.95 |  84.12x | 8311.82% |         73.33 |       0.01x |     -98.81% |
| ryml_yaml_tree_str               |  563.98 |  77.91x | 7690.63% |         79.18 |       0.01x |     -98.72% |
| ryml_yaml_tree_ostream           |  321.99 |  44.48x | 4347.88% |        138.68 |       0.02x |     -97.75% |
| ryml_yaml_tree_ofstream          |  300.95 |  41.57x | 4057.20% |        148.38 |       0.02x |     -97.59% |
| ryml_yaml_tree_file              |  355.12 |  49.06x | 4805.55% |        125.74 |       0.02x |     -97.96% |
| ryml_yaml_tree_str_file          |  521.23 |  72.00x | 7100.10% |         85.67 |       0.01x |     -98.61% |
| ryml_yaml_ievt_nosty_str_reserve |  573.38 |  79.20x | 7820.50% |         77.88 |       0.01x |     -98.74% |
| ryml_yaml_ievt_nosty_str         |  352.70 |  48.72x | 4772.12% |        126.60 |       0.02x |     -97.95% |
| ryml_yaml_ievt_nosty_ostream     |  225.97 |  31.21x | 3021.43% |        197.61 |       0.03x |     -96.80% |
| ryml_yaml_ievt_nosty_ofstream    |  217.89 |  30.10x | 2909.90% |        204.93 |       0.03x |     -96.68% |
| ryml_yaml_ievt_nosty_file        |  230.14 |  31.79x | 3079.08% |        194.03 |       0.03x |     -96.85% |
| ryml_yaml_ievt_nosty_str_file    |  335.76 |  46.38x | 4538.11% |        132.99 |       0.02x |     -97.84% |
| ryml_yaml_tree_nosty_str_reserve |  613.95 |  84.81x | 8380.89% |         72.73 |       0.01x |     -98.82% |
| ryml_yaml_tree_nosty_str         |  322.90 |  44.60x | 4360.41% |        138.29 |       0.02x |     -97.76% |
| ryml_yaml_tree_nosty_ostream     |  237.17 |  32.76x | 3176.13% |        188.28 |       0.03x |     -96.95% |
| ryml_yaml_tree_nosty_ofstream    |  226.23 |  31.25x | 3025.00% |        197.38 |       0.03x |     -96.80% |
| ryml_yaml_tree_nosty_file        |  255.25 |  35.26x | 3425.88% |        174.94 |       0.03x |     -97.16% |
| ryml_yaml_tree_nosty_str_file    |  295.83 |  40.86x | 3986.49% |        150.94 |       0.02x |     -97.55% |
| fyaml_str_reserve                |   19.00 |   2.62x |  162.44% |       2350.35 |       0.38x |     -61.90% |
| fyaml_str                        |   18.49 |   2.55x |  155.42% |       2414.92 |       0.39x |     -60.85% |
| fyaml_ostream                    |   18.11 |   2.50x |  150.19% |       2465.48 |       0.40x |     -60.03% |
| yamlcpp_                         |    7.24 |   1.00x |    0.00% |       6168.27 |       1.00x |       0.00% |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

