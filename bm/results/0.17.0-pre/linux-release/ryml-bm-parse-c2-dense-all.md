## parse benchmark: c2-dense

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-c2-dense-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-c2-dense-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: c2-dense

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-c2-dense-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-c2-dense-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-c2-dense: MB/s](./ryml-bm-parse-c2-dense-all-mega_bytes_per_second.png)](./ryml-bm-parse-c2-dense-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-c2-dense: CPU time](./ryml-bm-parse-c2-dense-all-cpu_time_ms.png)](./ryml-bm-parse-c2-dense-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                                  parse benchmark: c2-dense                                                  |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   |  371.13 |  32.59x | 3159.19% |          1.78 |       0.03x |     -96.93% |
| ryml_yaml_ievt_resize_inplace_nofilter           |  189.32 |  16.63x | 1562.61% |          3.48 |       0.06x |     -93.99% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     |  369.77 |  32.47x | 3147.26% |          1.78 |       0.03x |     -96.92% |
| ryml_yaml_ievt_resize_inplace_reuse              |  370.85 |  32.57x | 3156.78% |          1.78 |       0.03x |     -96.93% |
| ryml_yaml_ievt_resize_inplace_reserve            |  371.63 |  32.64x | 3163.64% |          1.77 |       0.03x |     -96.94% |
| ryml_yaml_ievt_resize_inplace                    |  188.85 |  16.58x | 1558.46% |          3.49 |       0.06x |     -93.97% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  382.79 |  33.62x | 3261.57% |          1.72 |       0.03x |     -97.03% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |  127.09 |  11.16x | 1016.12% |          5.18 |       0.09x |     -91.04% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  382.34 |  33.58x | 3257.66% |          1.72 |       0.03x |     -97.02% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  383.47 |  33.68x | 3267.58% |          1.72 |       0.03x |     -97.03% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  382.84 |  33.62x | 3262.04% |          1.72 |       0.03x |     -97.03% |
| ryml_yaml_ievt_noresize_inplace                  |  192.44 |  16.90x | 1589.94% |          3.42 |       0.06x |     -94.08% |
| ryml_yaml_tree_inplace_nofilter_reserve          |  353.34 |  31.03x | 3002.97% |          1.86 |       0.03x |     -96.78% |
| ryml_yaml_tree_inplace_nofilter                  |  369.32 |  32.43x | 3143.28% |          1.78 |       0.03x |     -96.92% |
| ryml_yaml_tree_inplace_reuse_reserve             |  373.95 |  32.84x | 3183.98% |          1.76 |       0.03x |     -96.95% |
| ryml_yaml_tree_inplace_reuse                     |  372.29 |  32.69x | 3169.38% |          1.77 |       0.03x |     -96.94% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  371.62 |  32.64x | 3163.55% |          1.77 |       0.03x |     -96.94% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  370.41 |  32.53x | 3152.90% |          1.78 |       0.03x |     -96.93% |
| ryml_yaml_tree_inplace_reserve                   |  371.81 |  32.65x | 3165.14% |          1.77 |       0.03x |     -96.94% |
| ryml_yaml_tree_inplace                           |  370.70 |  32.55x | 3155.47% |          1.78 |       0.03x |     -96.93% |
| ryml_yaml_tree_arena_nofilter_reserve            |  363.73 |  31.94x | 3094.24% |          1.81 |       0.03x |     -96.87% |
| ryml_yaml_tree_arena_nofilter                    |  362.53 |  31.84x | 3083.65% |          1.82 |       0.03x |     -96.86% |
| ryml_yaml_tree_arena_reuse_reserve               |  361.21 |  31.72x | 3072.05% |          1.82 |       0.03x |     -96.85% |
| ryml_yaml_tree_arena_reuse                       |  361.80 |  31.77x | 3077.29% |          1.82 |       0.03x |     -96.85% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  360.60 |  31.67x | 3066.78% |          1.83 |       0.03x |     -96.84% |
| ryml_yaml_tree_arena_reuse_nofilter              |  359.89 |  31.61x | 3060.51% |          1.83 |       0.03x |     -96.84% |
| ryml_yaml_tree_arena_reserve                     |  358.37 |  31.47x | 3047.19% |          1.84 |       0.03x |     -96.82% |
| ryml_yaml_tree_arena                             |  361.37 |  31.73x | 3073.45% |          1.82 |       0.03x |     -96.85% |
| libyaml_arena                                    |  130.13 |  11.43x | 1042.77% |          5.06 |       0.09x |     -91.25% |
| libyaml_arena_reuse                              |  131.74 |  11.57x | 1056.89% |          5.00 |       0.09x |     -91.36% |
| libfyaml_arena                                   |    1.02 |   0.09x |  -91.09% |        649.11 |      11.22x |    1021.82% |
| yamlcpp_arena                                    |   11.39 |   1.00x |    0.00% |         57.86 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

