## parse benchmark: dquo-dense

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-dquo-dense-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-dquo-dense-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: dquo-dense

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-dquo-dense-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-dquo-dense-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-dquo-dense: MB/s](./ryml-bm-parse-dquo-dense-all-mega_bytes_per_second.png)](./ryml-bm-parse-dquo-dense-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-dquo-dense: CPU time](./ryml-bm-parse-dquo-dense-all-cpu_time_ms.png)](./ryml-bm-parse-dquo-dense-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                                 parse benchmark: dquo-dense                                                 |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   |  398.74 |  21.64x | 2064.08% |          1.80 |       0.05x |     -95.38% |
| ryml_yaml_ievt_resize_inplace_nofilter           |  201.98 |  10.96x |  996.21% |          3.56 |       0.09x |     -90.88% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     |  398.19 |  21.61x | 2061.10% |          1.81 |       0.05x |     -95.37% |
| ryml_yaml_ievt_resize_inplace_reuse              |  192.75 |  10.46x |  946.10% |          3.73 |       0.10x |     -90.44% |
| ryml_yaml_ievt_resize_inplace_reserve            |  195.62 |  10.62x |  961.67% |          3.67 |       0.09x |     -90.58% |
| ryml_yaml_ievt_resize_inplace                    |   99.15 |   5.38x |  438.09% |          7.25 |       0.19x |     -81.42% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  414.83 |  22.51x | 2151.38% |          1.73 |       0.04x |     -95.56% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |  138.95 |   7.54x |  654.13% |          5.17 |       0.13x |     -86.74% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  415.31 |  22.54x | 2154.02% |          1.73 |       0.04x |     -95.56% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  204.40 |  11.09x | 1009.34% |          3.52 |       0.09x |     -90.99% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  204.04 |  11.07x | 1007.35% |          3.52 |       0.09x |     -90.97% |
| ryml_yaml_ievt_noresize_inplace                  |  101.32 |   5.50x |  449.86% |          7.10 |       0.18x |     -81.81% |
| ryml_yaml_tree_inplace_nofilter_reserve          |  402.96 |  21.87x | 2086.97% |          1.78 |       0.05x |     -95.43% |
| ryml_yaml_tree_inplace_nofilter                  |  401.92 |  21.81x | 2081.34% |          1.79 |       0.05x |     -95.42% |
| ryml_yaml_tree_inplace_reuse_reserve             |  203.46 |  11.04x | 1004.25% |          3.53 |       0.09x |     -90.94% |
| ryml_yaml_tree_inplace_reuse                     |  202.58 |  10.99x |  999.46% |          3.55 |       0.09x |     -90.90% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  402.75 |  21.86x | 2085.83% |          1.78 |       0.05x |     -95.43% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  402.43 |  21.84x | 2084.08% |          1.79 |       0.05x |     -95.42% |
| ryml_yaml_tree_inplace_reserve                   |  203.28 |  11.03x | 1003.26% |          3.54 |       0.09x |     -90.94% |
| ryml_yaml_tree_inplace                           |  203.07 |  11.02x | 1002.14% |          3.54 |       0.09x |     -90.93% |
| ryml_yaml_tree_arena_nofilter_reserve            |  392.82 |  21.32x | 2031.95% |          1.83 |       0.05x |     -95.31% |
| ryml_yaml_tree_arena_nofilter                    |  393.00 |  21.33x | 2032.92% |          1.83 |       0.05x |     -95.31% |
| ryml_yaml_tree_arena_reuse_reserve               |  201.04 |  10.91x |  991.12% |          3.58 |       0.09x |     -90.84% |
| ryml_yaml_tree_arena_reuse                       |  200.98 |  10.91x |  990.75% |          3.58 |       0.09x |     -90.83% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  391.57 |  21.25x | 2025.12% |          1.84 |       0.05x |     -95.29% |
| ryml_yaml_tree_arena_reuse_nofilter              |  385.52 |  20.92x | 1992.31% |          1.86 |       0.05x |     -95.22% |
| ryml_yaml_tree_arena_reserve                     |  200.94 |  10.91x |  990.57% |          3.58 |       0.09x |     -90.83% |
| ryml_yaml_tree_arena                             |  201.04 |  10.91x |  991.10% |          3.58 |       0.09x |     -90.83% |
| libyaml_arena                                    |  122.39 |   6.64x |  564.23% |          5.87 |       0.15x |     -84.95% |
| libyaml_arena_reuse                              |  123.83 |   6.72x |  572.07% |          5.81 |       0.15x |     -85.12% |
| libfyaml_arena                                   |    0.98 |   0.05x |  -94.69% |        734.30 |      18.82x |    1782.04% |
| yamlcpp_arena                                    |   18.43 |   1.00x |    0.00% |         39.02 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

