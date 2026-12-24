## parse benchmark: travis

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-travis-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-travis-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: travis

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-travis-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-travis-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-travis: MB/s](./ryml-bm-parse-travis-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-travis-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-travis: CPU time](./ryml-bm-parse-travis-cmp-cpu_time_ms.png)](./ryml-bm-parse-travis-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                                    parse benchmark: travis                                     |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  297.73 |  25.60x | 2459.51% |          0.01 |       0.04x |     -96.09% |
| ryml.ievt_noresize  |  295.19 |  25.38x | 2437.67% |          0.01 |       0.04x |     -96.06% |
| ryml.tree           |  291.79 |  25.08x | 2408.42% |          0.01 |       0.04x |     -96.01% |
| libyaml_arena       |   86.61 |   7.45x |  644.58% |          0.05 |       0.13x |     -86.57% |
| libyaml_arena_reuse |   86.63 |   7.45x |  644.77% |          0.05 |       0.13x |     -86.57% |
| libfyaml_arena      |   62.32 |   5.36x |  435.74% |          0.07 |       0.19x |     -81.33% |
| yamlcpp_arena       |   11.63 |   1.00x |    0.00% |          0.35 |       1.00x |       0.00% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```

