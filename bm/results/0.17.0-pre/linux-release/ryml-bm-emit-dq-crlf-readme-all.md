## emit benchmark: dq-crlf-readme

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-dq-crlf-readme-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-dq-crlf-readme-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: dq-crlf-readme

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-dq-crlf-readme-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-dq-crlf-readme-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-dq-crlf-readme: MB/s](./ryml-bm-emit-dq-crlf-readme-all-mega_bytes_per_second.png)](./ryml-bm-emit-dq-crlf-readme-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-dq-crlf-readme: CPU time](./ryml-bm-emit-dq-crlf-readme-all-cpu_time_ms.png)](./ryml-bm-emit-dq-crlf-readme-all-cpu_time_ms.png)

```
+-------------------------------------------------------------------------------------------------------------+
|                                        emit benchmark: dq-crlf-readme                                       |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       |  722.27 |  10.91x |  990.61% |          0.21 |       0.09x |     -90.83% |
| ryml_yaml_ievt_str               |  755.49 |  11.41x | 1040.77% |          0.21 |       0.09x |     -91.23% |
| ryml_yaml_ievt_ostream           |  569.54 |   8.60x |  759.99% |          0.27 |       0.12x |     -88.37% |
| ryml_yaml_ievt_ofstream          |  416.79 |   6.29x |  529.35% |          0.37 |       0.16x |     -84.11% |
| ryml_yaml_ievt_file              |  515.56 |   7.78x |  678.48% |          0.30 |       0.13x |     -87.15% |
| ryml_yaml_ievt_str_file          |  730.91 |  11.04x | 1003.65% |          0.21 |       0.09x |     -90.94% |
| ryml_yaml_tree_str_reserve       |  566.23 |   8.55x |  754.99% |          0.27 |       0.12x |     -88.30% |
| ryml_yaml_tree_str               |  578.65 |   8.74x |  773.74% |          0.27 |       0.11x |     -88.55% |
| ryml_yaml_tree_ostream           |  749.86 |  11.32x | 1032.26% |          0.21 |       0.09x |     -91.17% |
| ryml_yaml_tree_ofstream          |  626.05 |   9.45x |  845.32% |          0.25 |       0.11x |     -89.42% |
| ryml_yaml_tree_file              |  516.81 |   7.80x |  680.36% |          0.30 |       0.13x |     -87.19% |
| ryml_yaml_tree_str_file          |  566.87 |   8.56x |  755.96% |          0.27 |       0.12x |     -88.32% |
| ryml_yaml_ievt_nosty_str_reserve |  723.12 |  10.92x |  991.89% |          0.21 |       0.09x |     -90.84% |
| ryml_yaml_ievt_nosty_str         |  754.26 |  11.39x | 1038.91% |          0.21 |       0.09x |     -91.22% |
| ryml_yaml_ievt_nosty_ostream     |  569.08 |   8.59x |  759.30% |          0.27 |       0.12x |     -88.36% |
| ryml_yaml_ievt_nosty_ofstream    |  417.89 |   6.31x |  531.00% |          0.37 |       0.16x |     -84.15% |
| ryml_yaml_ievt_nosty_file        |  515.55 |   7.78x |  678.46% |          0.30 |       0.13x |     -87.15% |
| ryml_yaml_ievt_nosty_str_file    |  728.08 |  10.99x |  999.38% |          0.21 |       0.09x |     -90.90% |
| ryml_yaml_tree_nosty_str_reserve |  570.23 |   8.61x |  761.03% |          0.27 |       0.12x |     -88.39% |
| ryml_yaml_tree_nosty_str         |  580.96 |   8.77x |  777.24% |          0.27 |       0.11x |     -88.60% |
| ryml_yaml_tree_nosty_ostream     |  756.39 |  11.42x | 1042.13% |          0.21 |       0.09x |     -91.24% |
| ryml_yaml_tree_nosty_ofstream    |  622.84 |   9.40x |  840.47% |          0.25 |       0.11x |     -89.37% |
| ryml_yaml_tree_nosty_file        |  517.88 |   7.82x |  681.99% |          0.30 |       0.13x |     -87.21% |
| ryml_yaml_tree_nosty_str_file    |  568.25 |   8.58x |  758.03% |          0.27 |       0.12x |     -88.35% |
| fyaml_str_reserve                |   43.72 |   0.66x |  -33.99% |          3.55 |       1.51x |      51.49% |
| fyaml_str                        |   43.69 |   0.66x |  -34.03% |          3.55 |       1.52x |      51.59% |
| fyaml_ostream                    |   43.50 |   0.66x |  -34.31% |          3.57 |       1.52x |      52.23% |
| yamlcpp_                         |   66.23 |   1.00x |    0.00% |          2.34 |       1.00x |       0.00% |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

