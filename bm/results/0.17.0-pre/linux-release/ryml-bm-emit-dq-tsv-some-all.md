## emit benchmark: dq-tsv-some

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-dq-tsv-some-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-dq-tsv-some-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: dq-tsv-some

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-dq-tsv-some-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-dq-tsv-some-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-dq-tsv-some: MB/s](./ryml-bm-emit-dq-tsv-some-all-mega_bytes_per_second.png)](./ryml-bm-emit-dq-tsv-some-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-dq-tsv-some: CPU time](./ryml-bm-emit-dq-tsv-some-all-cpu_time_ms.png)](./ryml-bm-emit-dq-tsv-some-all-cpu_time_ms.png)

```
+-------------------------------------------------------------------------------------------------------------+
|                                         emit benchmark: dq-tsv-some                                         |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       |  491.85 |   7.12x |  611.81% |          5.36 |       0.14x |     -85.95% |
| ryml_yaml_ievt_str               |  519.73 |   7.52x |  652.16% |          5.07 |       0.13x |     -86.70% |
| ryml_yaml_ievt_ostream           |  450.59 |   6.52x |  552.11% |          5.85 |       0.15x |     -84.67% |
| ryml_yaml_ievt_ofstream          |  360.60 |   5.22x |  421.87% |          7.31 |       0.19x |     -80.84% |
| ryml_yaml_ievt_file              |  436.70 |   6.32x |  532.00% |          6.04 |       0.16x |     -84.18% |
| ryml_yaml_ievt_str_file          |  485.62 |   7.03x |  602.79% |          5.43 |       0.14x |     -85.77% |
| ryml_yaml_tree_str_reserve       |  484.15 |   7.01x |  600.68% |          5.45 |       0.14x |     -85.73% |
| ryml_yaml_tree_str               |  496.28 |   7.18x |  618.23% |          5.31 |       0.14x |     -86.08% |
| ryml_yaml_tree_ostream           |  521.98 |   7.55x |  655.42% |          5.05 |       0.13x |     -86.76% |
| ryml_yaml_tree_ofstream          |  482.88 |   6.99x |  598.83% |          5.46 |       0.14x |     -85.69% |
| ryml_yaml_tree_file              |  439.82 |   6.37x |  536.52% |          6.00 |       0.16x |     -84.29% |
| ryml_yaml_tree_str_file          |  480.66 |   6.96x |  595.61% |          5.49 |       0.14x |     -85.62% |
| ryml_yaml_ievt_nosty_str_reserve |  501.17 |   7.25x |  625.31% |          5.26 |       0.14x |     -86.21% |
| ryml_yaml_ievt_nosty_str         |  471.50 |   6.82x |  582.37% |          5.59 |       0.15x |     -85.35% |
| ryml_yaml_ievt_nosty_ostream     |  420.03 |   6.08x |  507.88% |          6.28 |       0.16x |     -83.55% |
| ryml_yaml_ievt_nosty_ofstream    |  340.08 |   4.92x |  392.18% |          7.75 |       0.20x |     -79.68% |
| ryml_yaml_ievt_nosty_file        |  405.03 |   5.86x |  486.16% |          6.51 |       0.17x |     -82.94% |
| ryml_yaml_ievt_nosty_str_file    |  459.75 |   6.65x |  565.36% |          5.74 |       0.15x |     -84.97% |
| ryml_yaml_tree_nosty_str_reserve |  492.86 |   7.13x |  613.27% |          5.35 |       0.14x |     -85.98% |
| ryml_yaml_tree_nosty_str         |  454.55 |   6.58x |  557.84% |          5.80 |       0.15x |     -84.80% |
| ryml_yaml_tree_nosty_ostream     |  475.94 |   6.89x |  588.79% |          5.54 |       0.15x |     -85.48% |
| ryml_yaml_tree_nosty_ofstream    |  445.20 |   6.44x |  544.30% |          5.92 |       0.16x |     -84.48% |
| ryml_yaml_tree_nosty_file        |  406.81 |   5.89x |  488.75% |          6.48 |       0.17x |     -83.01% |
| ryml_yaml_tree_nosty_str_file    |  439.85 |   6.37x |  536.55% |          6.00 |       0.16x |     -84.29% |
| fyaml_str_reserve                |   38.73 |   0.56x |  -43.95% |         68.08 |       1.78x |      78.40% |
| fyaml_str                        |   38.23 |   0.55x |  -44.68% |         68.98 |       1.81x |      80.76% |
| fyaml_ostream                    |   40.02 |   0.58x |  -42.08% |         65.89 |       1.73x |      72.65% |
| yamlcpp_                         |   69.10 |   1.00x |    0.00% |         38.16 |       1.00x |       0.00% |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

