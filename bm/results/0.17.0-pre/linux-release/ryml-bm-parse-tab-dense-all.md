## parse benchmark: tab-dense

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-tab-dense-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-tab-dense-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: tab-dense

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-tab-dense-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-tab-dense-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-tab-dense: MB/s](./ryml-bm-parse-tab-dense-all-mega_bytes_per_second.png)](./ryml-bm-parse-tab-dense-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-tab-dense: CPU time](./ryml-bm-parse-tab-dense-all-cpu_time_ms.png)](./ryml-bm-parse-tab-dense-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                                  parse benchmark: tab-dense                                                 |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   |  485.29 |  29.50x | 2849.71% |          1.50 |       0.03x |     -96.61% |
| ryml_yaml_ievt_resize_inplace_nofilter           |  245.35 |  14.91x | 1391.33% |          2.96 |       0.07x |     -93.29% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     |  486.86 |  29.59x | 2859.30% |          1.49 |       0.03x |     -96.62% |
| ryml_yaml_ievt_resize_inplace_reuse              |  244.53 |  14.86x | 1386.35% |          2.97 |       0.07x |     -93.27% |
| ryml_yaml_ievt_resize_inplace_reserve            |  243.15 |  14.78x | 1377.91% |          2.99 |       0.07x |     -93.23% |
| ryml_yaml_ievt_resize_inplace                    |  124.42 |   7.56x |  656.28% |          5.84 |       0.13x |     -86.78% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  532.48 |  32.37x | 3136.59% |          1.37 |       0.03x |     -96.91% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |  179.68 |  10.92x |  992.13% |          4.05 |       0.09x |     -90.84% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  536.70 |  32.62x | 3162.20% |          1.35 |       0.03x |     -96.93% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  231.51 |  14.07x | 1307.16% |          3.14 |       0.07x |     -92.89% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  232.44 |  14.13x | 1312.87% |          3.13 |       0.07x |     -92.92% |
| ryml_yaml_ievt_noresize_inplace                  |  118.74 |   7.22x |  621.74% |          6.12 |       0.14x |     -86.14% |
| ryml_yaml_tree_inplace_nofilter_reserve          |  501.62 |  30.49x | 2948.97% |          1.45 |       0.03x |     -96.72% |
| ryml_yaml_tree_inplace_nofilter                  |  496.35 |  30.17x | 2916.94% |          1.46 |       0.03x |     -96.69% |
| ryml_yaml_tree_inplace_reuse_reserve             |  254.04 |  15.44x | 1444.16% |          2.86 |       0.06x |     -93.52% |
| ryml_yaml_tree_inplace_reuse                     |  250.11 |  15.20x | 1420.22% |          2.91 |       0.07x |     -93.42% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  491.69 |  29.89x | 2888.66% |          1.48 |       0.03x |     -96.65% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  496.67 |  30.19x | 2918.88% |          1.46 |       0.03x |     -96.69% |
| ryml_yaml_tree_inplace_reserve                   |  251.33 |  15.28x | 1427.67% |          2.89 |       0.07x |     -93.45% |
| ryml_yaml_tree_inplace                           |  250.44 |  15.22x | 1422.23% |          2.90 |       0.07x |     -93.43% |
| ryml_yaml_tree_arena_nofilter_reserve            |  479.97 |  29.17x | 2817.39% |          1.51 |       0.03x |     -96.57% |
| ryml_yaml_tree_arena_nofilter                    |  483.63 |  29.40x | 2839.64% |          1.50 |       0.03x |     -96.60% |
| ryml_yaml_tree_arena_reuse_reserve               |  248.84 |  15.13x | 1412.51% |          2.92 |       0.07x |     -93.39% |
| ryml_yaml_tree_arena_reuse                       |  250.08 |  15.20x | 1420.07% |          2.91 |       0.07x |     -93.42% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  491.22 |  29.86x | 2885.77% |          1.48 |       0.03x |     -96.65% |
| ryml_yaml_tree_arena_reuse_nofilter              |  490.77 |  29.83x | 2883.05% |          1.48 |       0.03x |     -96.65% |
| ryml_yaml_tree_arena_reserve                     |  249.82 |  15.19x | 1418.51% |          2.91 |       0.07x |     -93.41% |
| ryml_yaml_tree_arena                             |  249.55 |  15.17x | 1416.81% |          2.91 |       0.07x |     -93.41% |
| libyaml_arena                                    |  106.75 |   6.49x |  548.85% |          6.81 |       0.15x |     -84.59% |
| libyaml_arena_reuse                              |  107.65 |   6.54x |  554.36% |          6.75 |       0.15x |     -84.72% |
| libfyaml_arena                                   |    0.55 |   0.03x |  -96.64% |       1314.07 |      29.74x |    2874.18% |
| yamlcpp_arena                                    |   16.45 |   1.00x |    0.00% |         44.18 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

