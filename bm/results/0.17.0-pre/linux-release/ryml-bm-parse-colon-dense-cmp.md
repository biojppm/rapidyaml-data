## parse benchmark: colon-dense

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-colon-dense-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-colon-dense-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: colon-dense

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-colon-dense-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-colon-dense-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-colon-dense: MB/s](./ryml-bm-parse-colon-dense-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-colon-dense-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-colon-dense: CPU time](./ryml-bm-parse-colon-dense-cmp-cpu_time_ms.png)](./ryml-bm-parse-colon-dense-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                                  parse benchmark: colon-dense                                  |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  354.56 |  29.60x | 2859.95% |          8.76 |       0.03x |     -96.62% |
| ryml.ievt_noresize  |  384.41 |  32.09x | 3109.19% |          8.08 |       0.03x |     -96.88% |
| ryml.tree           |  368.36 |  30.75x | 2975.19% |          8.43 |       0.03x |     -96.75% |
| libyaml_arena       |  107.20 |   8.95x |  794.90% |         28.98 |       0.11x |     -88.83% |
| libyaml_arena_reuse |   93.72 |   7.82x |  682.42% |         33.15 |       0.13x |     -87.22% |
| libfyaml_arena      |  142.66 |  11.91x | 1091.00% |         21.78 |       0.08x |     -91.60% |
| yamlcpp_arena       |   11.98 |   1.00x |    0.00% |        259.35 |       1.00x |       0.00% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```

