## parse benchmark: style_maps_blck_outer1000_inner100

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-style_maps_blck_outer1000_inner100-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-style_maps_blck_outer1000_inner100-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: style_maps_blck_outer1000_inner100

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-style_maps_blck_outer1000_inner100-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-style_maps_blck_outer1000_inner100-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-style_maps_blck_outer1000_inner100: MB/s](./ryml-bm-parse-style_maps_blck_outer1000_inner100-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-style_maps_blck_outer1000_inner100-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-style_maps_blck_outer1000_inner100: CPU time](./ryml-bm-parse-style_maps_blck_outer1000_inner100-cmp-cpu_time_ms.png)](./ryml-bm-parse-style_maps_blck_outer1000_inner100-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                      parse benchmark: style_maps_blck_outer1000_inner100                       |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  138.63 |  31.13x | 3013.08% |          7.06 |       0.03x |     -96.79% |
| ryml.ievt_noresize  |  152.84 |  34.32x | 3332.12% |          6.41 |       0.03x |     -97.09% |
| ryml.tree           |  136.26 |  30.60x | 2959.82% |          7.18 |       0.03x |     -96.73% |
| libyaml_arena       |   37.91 |   8.51x |  751.27% |         25.82 |       0.12x |     -88.25% |
| libyaml_arena_reuse |   41.13 |   9.24x |  823.59% |         23.80 |       0.11x |     -89.17% |
| libfyaml_arena      |    4.88 |   1.09x |    9.47% |        200.82 |       0.91x |      -8.65% |
| yamlcpp_arena       |    4.45 |   1.00x |    0.00% |        219.84 |       1.00x |       0.00% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```

