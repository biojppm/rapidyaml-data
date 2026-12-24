## parse benchmark: dq-dense1k

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-dq-dense1k-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-dq-dense1k-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: dq-dense1k

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-dq-dense1k-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-dq-dense1k-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-dq-dense1k: MB/s](./ryml-bm-parse-dq-dense1k-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-dq-dense1k-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-dq-dense1k: CPU time](./ryml-bm-parse-dq-dense1k-cmp-cpu_time_ms.png)](./ryml-bm-parse-dq-dense1k-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                                  parse benchmark: dq-dense1k                                   |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  212.86 |   8.18x |  718.12% |          5.80 |       0.12x |     -87.78% |
| ryml.ievt_noresize  |  220.09 |   8.46x |  745.92% |          5.61 |       0.12x |     -88.18% |
| ryml.tree           |  218.80 |   8.41x |  740.98% |          5.64 |       0.12x |     -88.11% |
| libyaml_arena       |  188.46 |   7.24x |  624.35% |          6.55 |       0.14x |     -86.19% |
| libyaml_arena_reuse |  188.03 |   7.23x |  622.70% |          6.56 |       0.14x |     -86.16% |
| libfyaml_arena      |   69.69 |   2.68x |  167.85% |         17.71 |       0.37x |     -62.67% |
| yamlcpp_arena       |   26.02 |   1.00x |    0.00% |         47.43 |       1.00x |       0.00% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```

