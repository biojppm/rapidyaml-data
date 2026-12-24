## parse benchmark: style_maps_blck_outer1000_inner1000

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-style_maps_blck_outer1000_inner1000-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-style_maps_blck_outer1000_inner1000-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: style_maps_blck_outer1000_inner1000

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-style_maps_blck_outer1000_inner1000-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-style_maps_blck_outer1000_inner1000-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-style_maps_blck_outer1000_inner1000: MB/s](./ryml-bm-parse-style_maps_blck_outer1000_inner1000-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-style_maps_blck_outer1000_inner1000-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-style_maps_blck_outer1000_inner1000: CPU time](./ryml-bm-parse-style_maps_blck_outer1000_inner1000-cmp-cpu_time_ms.png)](./ryml-bm-parse-style_maps_blck_outer1000_inner1000-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                      parse benchmark: style_maps_blck_outer1000_inner1000                      |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  143.48 |  31.70x | 3070.39% |         75.13 |       0.03x |     -96.85% |
| ryml.ievt_noresize  |  164.33 |  36.31x | 3531.00% |         65.60 |       0.03x |     -97.25% |
| ryml.tree           |  142.88 |  31.57x | 3057.08% |         75.45 |       0.03x |     -96.83% |
| libyaml_arena       |   32.40 |   7.16x |  615.93% |        332.70 |       0.14x |     -86.03% |
| libyaml_arena_reuse |   44.05 |   9.73x |  873.33% |        244.72 |       0.10x |     -89.73% |
| libfyaml_arena      |    0.75 |   0.16x |  -83.50% |      14440.12 |       6.06x |     506.24% |
| yamlcpp_arena       |    4.53 |   1.00x |    0.00% |       2381.92 |       1.00x |       0.00% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```

