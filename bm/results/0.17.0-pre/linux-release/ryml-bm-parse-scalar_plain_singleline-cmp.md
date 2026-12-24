## parse benchmark: scalar_plain_singleline

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-scalar_plain_singleline-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-scalar_plain_singleline-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: scalar_plain_singleline

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-scalar_plain_singleline-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-scalar_plain_singleline-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-scalar_plain_singleline: MB/s](./ryml-bm-parse-scalar_plain_singleline-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-scalar_plain_singleline-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-scalar_plain_singleline: CPU time](./ryml-bm-parse-scalar_plain_singleline-cmp-cpu_time_ms.png)](./ryml-bm-parse-scalar_plain_singleline-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                            parse benchmark: scalar_plain_singleline                            |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  312.38 |  29.16x | 2816.14% |          0.01 |       0.03x |     -96.57% |
| ryml.ievt_noresize  |  328.39 |  30.66x | 2965.59% |          0.01 |       0.03x |     -96.74% |
| ryml.tree           |  314.05 |  29.32x | 2831.76% |          0.01 |       0.03x |     -96.59% |
| libyaml_arena       |   86.58 |   8.08x |  708.28% |          0.05 |       0.12x |     -87.63% |
| libyaml_arena_reuse |   87.45 |   8.16x |  716.40% |          0.05 |       0.12x |     -87.75% |
| libfyaml_arena      |   63.25 |   5.90x |  490.45% |          0.07 |       0.17x |     -83.06% |
| yamlcpp_arena       |   10.71 |   1.00x |    0.00% |          0.44 |       1.00x |       0.00% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```

