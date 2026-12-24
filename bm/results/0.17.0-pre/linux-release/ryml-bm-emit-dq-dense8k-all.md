## emit benchmark: dq-dense8k

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-dq-dense8k-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-dq-dense8k-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: dq-dense8k

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-dq-dense8k-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-dq-dense8k-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-dq-dense8k: MB/s](./ryml-bm-emit-dq-dense8k-all-mega_bytes_per_second.png)](./ryml-bm-emit-dq-dense8k-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-dq-dense8k: CPU time](./ryml-bm-emit-dq-dense8k-all-cpu_time_ms.png)](./ryml-bm-emit-dq-dense8k-all-cpu_time_ms.png)

```
+-------------------------------------------------------------------------------------------------------------+
|                                          emit benchmark: dq-dense8k                                         |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_str_reserve       |  520.39 |   3.14x |  213.87% |          2.52 |       0.32x |     -68.14% |
| ryml_yaml_ievt_str               |  538.19 |   3.25x |  224.61% |          2.44 |       0.31x |     -69.19% |
| ryml_yaml_ievt_ostream           |  209.20 |   1.26x |   26.18% |          6.27 |       0.79x |     -20.75% |
| ryml_yaml_ievt_ofstream          |  208.61 |   1.26x |   25.82% |          6.29 |       0.79x |     -20.52% |
| ryml_yaml_ievt_file              |  331.48 |   2.00x |   99.93% |          3.96 |       0.50x |     -49.98% |
| ryml_yaml_ievt_str_file          |  504.84 |   3.04x |  204.49% |          2.60 |       0.33x |     -67.16% |
| ryml_yaml_tree_str_reserve       |  524.89 |   3.17x |  216.58% |          2.50 |       0.32x |     -68.41% |
| ryml_yaml_tree_str               |  535.09 |   3.23x |  222.74% |          2.45 |       0.31x |     -69.02% |
| ryml_yaml_tree_ostream           |  208.21 |   1.26x |   25.58% |          6.30 |       0.80x |     -20.37% |
| ryml_yaml_tree_ofstream          |  208.58 |   1.26x |   25.81% |          6.29 |       0.79x |     -20.51% |
| ryml_yaml_tree_file              |  336.51 |   2.03x |  102.97% |          3.90 |       0.49x |     -50.73% |
| ryml_yaml_tree_str_file          |  513.31 |   3.10x |  209.60% |          2.55 |       0.32x |     -67.70% |
| ryml_yaml_ievt_nosty_str_reserve |  515.84 |   3.11x |  211.13% |          2.54 |       0.32x |     -67.86% |
| ryml_yaml_ievt_nosty_str         | 1999.16 |  12.06x | 1105.79% |          0.66 |       0.08x |     -91.71% |
| ryml_yaml_ievt_nosty_ostream     | 1599.99 |   9.65x |  865.03% |          0.82 |       0.10x |     -89.64% |
| ryml_yaml_ievt_nosty_ofstream    | 1533.81 |   9.25x |  825.11% |          0.85 |       0.11x |     -89.19% |
| ryml_yaml_ievt_nosty_file        | 1527.87 |   9.22x |  821.53% |          0.86 |       0.11x |     -89.15% |
| ryml_yaml_ievt_nosty_str_file    | 1902.18 |  11.47x | 1047.29% |          0.69 |       0.09x |     -91.28% |
| ryml_yaml_tree_nosty_str_reserve |  524.17 |   3.16x |  216.15% |          2.50 |       0.32x |     -68.37% |
| ryml_yaml_tree_nosty_str         | 1664.66 |  10.04x |  904.03% |          0.79 |       0.10x |     -90.04% |
| ryml_yaml_tree_nosty_ostream     | 1950.10 |  11.76x | 1076.20% |          0.67 |       0.09x |     -91.50% |
| ryml_yaml_tree_nosty_ofstream    | 1862.77 |  11.24x | 1023.52% |          0.70 |       0.09x |     -91.10% |
| ryml_yaml_tree_nosty_file        | 1891.68 |  11.41x | 1040.96% |          0.69 |       0.09x |     -91.24% |
| ryml_yaml_tree_nosty_str_file    | 1640.48 |   9.89x |  889.45% |          0.80 |       0.10x |     -89.89% |
| fyaml_str_reserve                |   50.27 |   0.30x |  -69.68% |         26.08 |       3.30x |     229.78% |
| fyaml_str                        |   50.34 |   0.30x |  -69.64% |         26.05 |       3.29x |     229.35% |
| fyaml_ostream                    |   48.35 |   0.29x |  -70.84% |         27.12 |       3.43x |     242.93% |
| yamlcpp_                         |  165.80 |   1.00x |    0.00% |          7.91 |       1.00x |       0.00% |
+----------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

